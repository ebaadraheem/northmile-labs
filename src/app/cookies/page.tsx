import { LegalPage } from "@/components/sections/LegalPage";
import { buildMetadata } from "@/lib/seo";

export const metadata = buildMetadata({ title: "Cookie Policy", description: "How Northmile Labs uses cookies and local storage, and how to change your choice.", path: "/cookies" });

export default function Page() {
  return <LegalPage slug="cookies" />;
}
