import data from "@/made/cabinet.json";
import type { Book } from "@/lib/shelf";

export type GroupKey = keyof typeof data.groups;
export type Symptom = { slug: string; name: string; group: GroupKey };

export const groups = data.groups;
export const risk = data.risk;
export const regions = data.regions as Record<string, string>;
export const symptoms = data.symptoms as Symptom[];
const shelf = data.shelf as Record<string, Book[]>;

export const booksOf = (slug: string) => shelf[slug] ?? [];
export const findSymptom = (slug: string) => symptoms.find((s) => s.slug === slug);
