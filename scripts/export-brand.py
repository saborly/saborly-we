"""Export the supplied vector logo PDF without its page backgrounds.

Usage: python scripts/export-brand.py path/to/brand.pdf
Requires pypdf, pypdfium2 and Pillow. No artwork is redrawn or recolored.
"""
import io
import sys
from pathlib import Path

import pypdfium2 as pdfium
from pypdf import PdfReader, PdfWriter
from pypdf.generic import ContentStream, NameObject


def export(source: str) -> None:
    reader = PdfReader(source)
    names = ("red", "white", "red-white", "white-dark", "yellow")
    if len(reader.pages) != len(names):
        raise ValueError("Expected the five-page Saborly logo reference")
    destination = Path(__file__).resolve().parents[1] / "public/assets/brand"
    destination.mkdir(parents=True, exist_ok=True)
    for index, (page, name) in enumerate(zip(reader.pages, names)):
        content = ContentStream(page.get_contents(), reader)
        if index:
            # The first painted path on pages 2–5 is the full-page rectangle.
            # Remove only that path; keep colors, lettering and food artwork.
            start = next(i for i, (_, op) in enumerate(content.operations) if op == b"m")
            end = next(i for i in range(start, len(content.operations)) if content.operations[i][1] == b"f*")
            path = content.operations[start:end + 1]
            assert [op for _, op in path] == [b"m", b"l", b"l", b"l", b"h", b"f*"]
            assert float(path[0][0][0]) == 0 and float(path[2][0][1]) == 0
            del content.operations[start:end + 1]
        # The PDF also paints the B/R counters and a backing ellipse behind
        # the burger in the page color. Those are knockouts, not artwork.
        # Remove their vector paths so every variant works on any surface.
        knockouts = {324.87, 269.61, 328.2874}
        text_start = next(i for i, (_, op) in enumerate(content.operations) if op == b"BT")
        removed = 0
        for start in range(len(content.operations) - 1, -1, -1):
            args, operator = content.operations[start]
            is_counter = operator == b"m" and text_start - 30 < start < text_start and content.operations[start - 1][1] == b"scn" and round(float(args[1]), 4) in knockouts
            is_backing = operator == b"m" and round(float(args[1]), 4) in {389.9166, 389.1966} and [op for _, op in content.operations[start:start + 6]] == [b"m", b"c", b"c", b"c", b"c", b"f*"]
            if is_counter or is_backing:
                end = next(i for i in range(start, len(content.operations)) if content.operations[i][1] == b"f*")
                del content.operations[start:end + 1]
                removed += 1
        expected = 4 if index == 0 else 1
        assert removed == expected, f"Expected {expected} background knockouts, found {removed}"
        page[NameObject("/Contents")] = content
        writer = PdfWriter()
        writer.add_page(page)
        data = io.BytesIO()
        writer.write(data)
        document = pdfium.PdfDocument(data.getvalue())
        image = document[0].render(scale=3, fill_color=(0, 0, 0, 0)).to_pil().convert("RGBA")
        bounds = image.getchannel("A").getbbox()
        assert bounds is not None
        image = image.crop((bounds[0] - 6, bounds[1] - 6, bounds[2] + 6, bounds[3] + 6))
        output = destination / f"saborly-{name}.png"
        image.save(output, optimize=True)
        assert image.getchannel("A").getextrema() == (0, 255)
        print(output.name, image.size, "transparent RGBA")


if __name__ == "__main__":
    export(sys.argv[1])
