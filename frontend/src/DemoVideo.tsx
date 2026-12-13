import { useEffect, useRef, useState } from 'react'
import { DEMO_POSTER_SRC, DEMO_VIDEO_SRC, HIDE_KEY, shouldShowDemoAtStartup } from './demoVideoConfig'

export function DemoVideoModal({ onClose }: { onClose: () => void }) {
  const videoRef = useRef<HTMLVideoElement>(null)
  const closeRef = useRef<HTMLButtonElement>(null)
  const [hideAtStartup, setHideAtStartup] = useState(!shouldShowDemoAtStartup())

  useEffect(() => {
    closeRef.current?.focus()
    // The phone's back button closes the modal instead of leaving the site.
    window.history.pushState({ demoVideo: true }, '')
    const onPop = () => onClose()
    const onKey = (event: KeyboardEvent) => { if (event.key === 'Escape') close() }
    window.addEventListener('popstate', onPop)
    window.addEventListener('keydown', onKey)
    return () => { window.removeEventListener('popstate', onPop); window.removeEventListener('keydown', onKey) }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [])

  function close() {
    videoRef.current?.pause()
    if (window.history.state?.demoVideo) window.history.back()  // fires popstate → onClose
    else onClose()
  }

  function toggleHide(checked: boolean) {
    setHideAtStartup(checked)
    try { if (checked) localStorage.setItem(HIDE_KEY, '1'); else localStorage.removeItem(HIDE_KEY) } catch { /* private mode */ }
  }

  return (
    <div className="demo-backdrop" onClick={event => { if (event.target === event.currentTarget) close() }}>
      <section className="demo-modal" role="dialog" aria-modal="true" aria-labelledby="demo-title">
        <header className="demo-head">
          <h2 id="demo-title">Demo video (4:38)</h2>
          <button ref={closeRef} type="button" className="demo-x" aria-label="Close demo video" onClick={close}>×</button>
        </header>
        <video ref={videoRef} className="demo-video" src={DEMO_VIDEO_SRC} poster={DEMO_POSTER_SRC}
          controls playsInline preload="metadata" />
        <p className="demo-text">
          Kerem, a (fictional) glassblower from Beykoz, Istanbul, uses the guide to reach people who will visit his workshop:
          he registers, adds a blown-glass pitcher with its story, parts, tags, photo and an approximate location, replaces
          the photo with a better one, deletes a piece he no longer makes, and visitors find him by searching for Beykoz or
          filtering by Glass. The video ends with the project wiki (requirements, traceability, design, testing) and the
          Swagger API docs. English narration and subtitles.
        </p>
        <footer className="demo-foot">
          <label><input type="checkbox" checked={hideAtStartup} onChange={event => toggleHide(event.target.checked)} /> Don't show at startup</label>
          <button type="button" className="demo-close" onClick={close}>Close and explore the map</button>
        </footer>
      </section>
    </div>
  )
}
