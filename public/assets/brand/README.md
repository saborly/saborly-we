Saborly logos exported directly from the five-page supplied vector PDF.
The page backgrounds, background-colored letter counters on page 1, and
the backing ellipse behind the burger have been removed from the PDF paths
before rendering. The artwork, wording and colors are preserved.

- saborly-red.png: red lettering and dark tagline; light surfaces and headers.
- saborly-white.png: white lettering and tagline; colored surfaces and app prompt.
- saborly-red-white.png: red lettering and white tagline; dark surfaces.
- saborly-white-dark.png: white lettering and tagline; dark surfaces (PDF page 4).
- saborly-yellow.png: yellow lettering and white tagline; dark footer.

All five files are tightly cropped, high-resolution RGBA PNGs with true alpha,
including the letter counters and spaces in the food illustrations.

Use components/ui/BrandLogo.tsx for responsive sizing without distortion.
Re-export with: python scripts/export-brand.py path/to/reference.pdf
The optional export script requires pypdf, pypdfium2 and Pillow; the site does not.
