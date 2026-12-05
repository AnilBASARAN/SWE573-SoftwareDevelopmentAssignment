import type { Craft } from './types'

/**
 * Normalise text for searching: lower case, Turkish-aware and without accents,
 * so that "iznik" finds "İznik", "kutahya" finds "Kütahya" and "ISTANBUL" finds "Istanbul".
 */
export function normalize(text: string): string {
  return text
    .replace(/[İIı]/g, 'i') // JavaScript lower-cases "İ" to "i̇"; treat all Turkish i's as one letter
    .toLowerCase()
    .normalize('NFD')
    .replace(/[̀-ͯ]/g, '') // drop accents: ü→u, ş→s, ç→c, ğ→g, ö→o
    .replace(/\s+/g, ' ')
    .trim()
}

/** Every word of the query must appear somewhere in the given texts. */
function containsAllWords(texts: string[], query: string): boolean {
  const words = normalize(query).split(' ').filter(Boolean)
  if (words.length === 0) return true
  const haystack = normalize(texts.join(' | '))
  return words.every(word => haystack.includes(word))
}

/** Free-text search over a craft, including its tags and its parts. */
export function matchesSearch(craft: Craft, query: string): boolean {
  return containsAllWords([
    craft.name, craft.category, craft.location, craft.materials, craft.description, craft.production_process,
    ...craft.tags,
    ...craft.parts.flatMap(part => [part.name, part.materials]),
  ], query)
}

/** Material filter: the craft's own materials or the materials of any of its parts. */
export function matchesMaterial(craft: Craft, material: string): boolean {
  return containsAllWords([craft.materials, ...craft.parts.map(part => part.materials)], material)
}
