import { clsx, type ClassValue } from "clsx";

export const cn = (...inputs: ClassValue[]) => clsx(inputs);

export const formatDate = (iso: string) =>
  new Date(iso).toLocaleDateString("en-US", { year: "numeric", month: "long", day: "numeric", timeZone: "UTC" });

/** True when a config value is still an unfilled [PLACEHOLDER]. */
export const isUnfilled = (v?: string | null) => !v || v.includes("[");
