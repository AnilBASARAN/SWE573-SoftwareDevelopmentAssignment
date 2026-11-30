import type { SyntheticEvent } from 'react'

// Hide a craft photo that cannot be loaded instead of showing a broken image icon.
export function hideBrokenImage(event: SyntheticEvent<HTMLImageElement>) {
  event.currentTarget.style.display = 'none'
}
