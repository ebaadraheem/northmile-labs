import { ImageResponse } from "next/og";

export const ogSize = { width: 1200, height: 630 };

export function renderOg({ eyebrow, title }: { eyebrow: string; title: string }) {
  return new ImageResponse(
    (
      <div
        style={{
          width: "100%",
          height: "100%",
          display: "flex",
          flexDirection: "column",
          justifyContent: "space-between",
          padding: 72,
          background: "#05080f",
          backgroundImage:
            "radial-gradient(circle at 50% -10%, rgba(45,212,191,0.28), transparent 55%), linear-gradient(rgba(148,163,184,0.07) 1px, transparent 1px), linear-gradient(90deg, rgba(148,163,184,0.07) 1px, transparent 1px)",
          backgroundSize: "100% 100%, 56px 56px, 56px 56px",
          color: "#e7edf6",
          fontFamily: "sans-serif",
        }}
      >
        <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
          <svg width="56" height="56" viewBox="0 0 32 32">
            <rect x="1" y="1" width="30" height="30" rx="8" fill="#0b1120" stroke="#243047" />
            <path d="M16 6.5 22.5 20 16 16.8 9.5 20Z" fill="#2dd4bf" />
            <path d="M10 24.5h12" stroke="#e7edf6" strokeWidth="1.6" strokeLinecap="round" />
            <circle cx="22" cy="24.5" r="1.6" fill="#2dd4bf" />
          </svg>
          <div style={{ display: "flex", fontSize: 32, fontWeight: 600 }}>
            Northmile<span style={{ color: "#9aa8bc", fontWeight: 400, marginLeft: 8 }}>Labs</span>
          </div>
        </div>
        <div style={{ display: "flex", flexDirection: "column", gap: 22 }}>
          <div style={{ display: "flex", fontSize: 24, color: "#2dd4bf", letterSpacing: 2, textTransform: "uppercase" }}>{eyebrow}</div>
          <div style={{ display: "flex", fontSize: title.length > 60 ? 56 : 68, fontWeight: 700, lineHeight: 1.08, maxWidth: 1000, letterSpacing: -1.5 }}>
            {title}
          </div>
        </div>
        <div style={{ display: "flex", justifyContent: "space-between", fontSize: 24, color: "#9aa8bc" }}>
          <span>northmilelabs.com</span>
          <span>We go the extra mile.</span>
        </div>
      </div>
    ),
    ogSize,
  );
}
