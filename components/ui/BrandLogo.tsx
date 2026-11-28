import type { CSSProperties } from "react";

const variants = {
  red: { src: "/assets/brand/saborly-red.png", width: 2032, height: 531 },
  white: { src: "/assets/brand/saborly-white.png", width: 2048, height: 531 },
  "red-white": { src: "/assets/brand/saborly-red-white.png", width: 2054, height: 531 },
  "white-dark": { src: "/assets/brand/saborly-white-dark.png", width: 2048, height: 531 },
  yellow: { src: "/assets/brand/saborly-yellow.png", width: 2048, height: 531 },
};

/** Original PDF artwork, with transparent counters and its natural proportions. */
export function BrandLogo({ variant = "red", width = 160, alt = "Saborly", priority = false, style }: {
  variant?: keyof typeof variants;
  width?: number;
  alt?: string;
  priority?: boolean;
  style?: CSSProperties;
}) {
  const asset = variants[variant];
  return (
    // eslint-disable-next-line @next/next/no-img-element
    <img src={asset.src} alt={alt} width={asset.width} height={asset.height}
      loading={priority ? "eager" : "lazy"} decoding="async"
      style={{ display: "block", width, maxWidth: "100%", height: "auto", objectFit: "contain", ...style }} />
  );
}
