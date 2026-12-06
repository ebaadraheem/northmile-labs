"use client";

import { useEffect, useRef, useState } from "react";

/**
 * Demo screen recording that plays like a GIF: no controls bar, muted, looping.
 * Plays when scrolled into view and pauses off screen. Click to pause/resume.
 * Never autoplays for users who prefer reduced motion (they see the poster image).
 */
export function DemoVideo({
  src,
  poster,
  width,
  height,
  label,
}: {
  src: string;
  poster: string;
  width: number | string;
  height: number | string;
  label: string;
}) {
  const ref = useRef<HTMLVideoElement>(null);
  const [paused, setPaused] = useState(false);
  const userPaused = useRef(false);

  useEffect(() => {
    const v = ref.current;
    if (!v) return;
    if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) {
      userPaused.current = true;
      setPaused(true);
      return;
    }
    const io = new IntersectionObserver(
      ([e]) => {
        if (e.isIntersecting && !userPaused.current) v.play().catch(() => {});
        else v.pause();
      },
      { threshold: 0.4 },
    );
    io.observe(v);
    return () => io.disconnect();
  }, []);

  const toggle = () => {
    const v = ref.current;
    if (!v) return;
    if (v.paused) {
      userPaused.current = false;
      v.play().catch(() => {});
      setPaused(false);
    } else {
      userPaused.current = true;
      v.pause();
      setPaused(true);
    }
  };

  return (
    <figure className="not-prose my-10">
      <div className="relative overflow-hidden rounded-xl border border-line bg-surface-2 shadow-[0_30px_60px_-30px_rgb(0_0_0/0.35)]">
        <video
          ref={ref}
          src={src}
          poster={poster}
          width={Number(width)}
          height={Number(height)}
          muted
          loop
          playsInline
          preload="metadata"
          disablePictureInPicture
          controlsList="nodownload nofullscreen noremoteplayback"
          onContextMenu={(e) => e.preventDefault()}
          aria-label={label}
          className="block h-auto w-full"
        />
        <button
          type="button"
          onClick={toggle}
          aria-label={paused ? "Play video" : "Pause video"}
          className="group absolute inset-0 flex items-end justify-end p-3"
        >
          <span
            className={`rounded-full bg-black/55 px-3 py-1.5 text-xs font-medium text-white backdrop-blur transition-opacity ${
              paused ? "opacity-100" : "opacity-0 group-hover:opacity-100 group-focus-visible:opacity-100"
            }`}
          >
            {paused ? "▶ Play" : "❚❚ Pause"}
          </span>
        </button>
      </div>
      <figcaption className="mt-3 text-center text-sm text-muted">{label}</figcaption>
    </figure>
  );
}