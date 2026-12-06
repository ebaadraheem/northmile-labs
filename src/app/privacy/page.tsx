import { LegalPage } from "@/components/sections/LegalPage";
import { buildMetadata } from "@/lib/seo";

export const metadata = buildMetadata({ title: "Privacy Policy", description: "How Northmile Labs collects, uses and protects personal information.", path: "/privacy" });

export default function Page() {
  return <LegalPage slug="privacy" />;
}
