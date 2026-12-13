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
          <h2 id="demo-title">Demo video (5 min)</h2>
          <button ref={closeRef} type="button" className="demo-x" aria-label="Close demo video" onClick={close}>×</button>
        </header>
        <video ref={videoRef} className="demo-video" src={DEMO_VIDEO_SRC} poster={DEMO_POSTER_SRC}
          controls playsInline preload="metadata" />
        <p className="demo-text">
          A short tour: browse crafts on the map without an account, search and filter, open a craft,
          log in, add a craft with parts, tags, a photo and an approximate location, suggest a category,
          owner-only editing and the API documentation.
        </p>
        <footer className="demo-foot">
          <label><input type="checkbox" checked={hideAtStartup} onChange={event => toggleHide(event.target.checked)} /> Don't show at startup</label>
          <button type="button" className="demo-close" onClick={close}>Close and explore the map</button>
        </footer>
      </section>
    </div>
  )
}
