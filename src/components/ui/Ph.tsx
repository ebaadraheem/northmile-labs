import { isUnfilled } from "@/lib/utils";

/** Renders a config value; highlights it if it's still an unfilled [PLACEHOLDER]. */
export function Ph({ value }: { value: string }) {
  if (isUnfilled(value)) return <span className="placeholder-tag">{value}</span>;
  return <>{value}</>;
}
