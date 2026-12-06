import { ogSize, renderOg } from "@/lib/og";
export const dynamic = "force-static";

export const alt = "Northmile Labs: software and AI that win customers and save time";
export const size = ogSize;
export const contentType = "image/png";

export default function Image() {
  return renderOg({ eyebrow: "Software & AI agency", title: "Software and AI that win customers and give you time back." });
}
