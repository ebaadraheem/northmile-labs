import { LegalPage } from "@/components/sections/LegalPage";
import { buildMetadata } from "@/lib/seo";

export const metadata = buildMetadata({ title: "Terms of Service", description: "The terms that apply to using the Northmile Labs website.", path: "/terms" });

export default function Page() {
  return <LegalPage slug="terms" />;
}
