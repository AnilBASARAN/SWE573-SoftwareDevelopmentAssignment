// Weight and volume can be entered in a chosen unit; the API stores grams and litres (FR-07, FR-12).
export type WeightUnit = 'g' | 'kg'
export type VolumeUnit = 'ml' | 'L'

/** Convert an optional weight to whole grams. Empty stays empty (the field is optional). */
export function toGrams(value: string, unit: WeightUnit): string {
  if (value.trim() === '') return ''
  const number = Number(value)
  if (!Number.isFinite(number)) return value // let the API report the invalid value
  return String(Math.round(unit === 'kg' ? number * 1000 : number))
}

/** Convert an optional volume to litres with at most 3 decimals. Empty stays empty. */
export function toLitres(value: string, unit: VolumeUnit): string {
  if (value.trim() === '') return ''
  const number = Number(value)
  if (!Number.isFinite(number)) return value
  return String(Math.round((unit === 'ml' ? number / 1000 : number) * 1000) / 1000)
}
