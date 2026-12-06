// A part of a craft. Weight is in grams and volume in litres; both are optional.
export type CraftPart = { name: string; materials: string; weight: number | null; volume: string | null }

// A part as edited in the form: measurements are kept as the text the user typed.
export type CraftPartRow = { name: string; materials: string; weight: string; weightUnit: 'g' | 'kg'; volume: string; volumeUnit: 'ml' | 'L' }

// Shape of a craft as returned by GET /api/crafts/.
export type Craft = {
  id: number
  name: string
  description: string
  category: string
  location: string
  materials: string
  weight: number | null
  volume: string | null
  production_process: string
  can_edit: boolean
  owner: string | null
  tags: string[]
  parts: CraftPart[]
  image: string | null
  latitude: number | null
  longitude: number | null
}
