import { useEffect, useState } from 'react'

// The demo video is served from frontend/public/demo/ (copied to the site root by Vite).
export const DEMO_VIDEO_SRC = '/demo/local-craft-demo.mp4'
export const DEMO_POSTER_SRC = '/demo/local-craft-demo-poster.jpg'
export const HIDE_KEY = 'demoVideoHidden'

/** Checks once that the video file exists, so the modal and button stay hidden until it is deployed. */
export function useDemoVideoAvailable() {
  const [available, setAvailable] = useState(false)
  useEffect(() => {
    const controller = new AbortController()
    fetch(DEMO_VIDEO_SRC, { method: 'HEAD', signal: controller.signal })
      .then(response => setAvailable(response.ok && (response.headers.get('Content-Type') ?? '').startsWith('video/')))
      .catch(() => { /* no video yet */ })
    return () => controller.abort()
  }, [])
  return available
}

export function shouldShowDemoAtStartup() {
  try { return localStorage.getItem(HIDE_KEY) !== '1' } catch { return true }
}
