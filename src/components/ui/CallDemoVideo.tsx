"use client";

import { useRef, useState } from "react";

/**
 * A recorded demo meant to be watched with sound (unlike DemoVideo, which loops muted like a GIF).
 * Shows the poster and a play button; the video file is only fetched once the visitor presses play.
 */
export function CallDemoVideo({
  src,
  poster,
  label,
  duration,
  caption,
}: {
  src: string;
  poster: string;
  label: string;
  duration: string;
  caption?: string;
}) {
  const ref = useRef<HTMLVideoElement>(null);
  const [started, setStarted] = useState(false);

  const start = () => {
    setStarted(true);
    const v = ref.current;
    if (!v) return;
    v.preload = "auto";
    v.play().catch(() => {});
  };

  return (
    <figure className="not-prose">
      <div className="relative overflow-hidden rounded-2xl border border-line bg-surface-2 shadow-[0_30px_60px_-30px_rgb(0_0_0/0.45)]">
        <video
          ref={ref}
          src={src}
          poster={poster}
          width={1280}
          height={720}
          preload="none"
          playsInline
          controls={started}
          controlsList="nodownload noremoteplayback"
          disablePictureInPicture
          onContextMenu={(e) => e.preventDefault()}
          aria-label={label}
          className="block aspect-video h-auto w-full bg-black"
        />
        {!started && (
          <button
            type="button"
            onClick={start}
            aria-label={`Play: ${label}`}
            className="group absolute inset-0 flex items-center justify-center bg-black/25 transition-colors hover:bg-black/15"
          >
            <span className="flex items-center gap-3 rounded-full bg-accent py-3 pl-4 pr-6 text-sm font-semibold text-accent-fg shadow-[0_10px_40px_-8px_var(--glow)] transition-transform duration-200 group-hover:scale-105 group-focus-visible:scale-105">
              <svg viewBox="0 0 24 24" aria-hidden className="h-5 w-5 fill-current">
                <path d="M8 5.5v13a1 1 0 0 0 1.52.85l10.4-6.5a1 1 0 0 0 0-1.7L9.52 4.65A1 1 0 0 0 8 5.5Z" />
              </svg>
              Play the real call · {duration}
            </span>
          </button>
        )}
      </div>
      {caption && <figcaption className="mt-3 text-center text-sm text-muted">{caption}</figcaption>}
    </figure>
  );
}
