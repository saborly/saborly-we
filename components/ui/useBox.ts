"use client";
import { useEffect, useState } from "react";

/** LayoutBuilder equivalent: measures an element's content box (width/height). */
export function useBox<T extends HTMLElement = HTMLDivElement>() {
  // Callback ref (held in state), not useRef: the element can mount after the first
  // render (e.g. behind a loading spinner), and measuring must start whenever it does.
  const [el, ref] = useState<T | null>(null);
  const [box, setBox] = useState({ width: 0, height: 0, measured: false });
  useEffect(() => {
    if (!el) return;
    const update = () => setBox({ width: el.clientWidth, height: el.clientHeight, measured: true });
    const ro = new ResizeObserver(update);
    ro.observe(el);
    update();
    return () => ro.disconnect();
  }, [el]);
  return { ref, ...box };
}
