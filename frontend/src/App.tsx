
import { useEffect, useState } from 'react'
import type { FormEvent } from 'react'
import { MapContainer, TileLayer, Marker, Popup, Tooltip, useMapEvents } from 'react-leaflet'
import 'leaflet/dist/leaflet.css'
import L from 'leaflet'
import markerIcon from 'leaflet/dist/images/marker-icon.png'
import markerIcon2x from 'leaflet/dist/images/marker-icon-2x.png'
import markerShadow from 'leaflet/dist/images/marker-shadow.png'
import './App.css'
import CraftDetail from './CraftDetail'
import { hideBrokenImage } from './hideBrokenImage'
import { matchesMaterial, matchesSearch } from './search'
import { toGrams, toLitres } from './units'
import { DemoVideoModal } from './DemoVideo'
import { shouldShowDemoAtStartup, useDemoVideoAvailable } from './demoVideoConfig'
import type { VolumeUnit, WeightUnit } from './units'
import type { Craft, CraftPartRow } from './types'

// Bundled builds cannot resolve Leaflet's default marker image paths, so set them explicitly.
L.Icon.Default.imagePath = ''
L.Icon.Default.mergeOptions({ iconUrl: markerIcon, iconRetinaUrl: markerIcon2x, shadowUrl: markerShadow })


function LocationPicker({ onSelect }: { onSelect: (lat: string, lng: string) => void }) {
  useMapEvents({
    click(event) {
      const { lat, lng } = event.latlng
      if (lat >= -85 && lat <= 85 && lng >= -180 && lng <= 180) {
        onSelect(lat.toFixed(2), lng.toFixed(2))
      }
    },
  })
  return null
}

function App() {
  const [categories, setCategories] = useState<string[]>([])
  const [suggestion, setSuggestion] = useState('')
  const [editing, setEditing] = useState<Craft | null>(null)
  const [partRows, setPartRows] = useState<CraftPartRow[]>([])
  const [latitude, setLatitude] = useState('')
  const [longitude, setLongitude] = useState('')
  const [crafts, setCrafts] = useState<Craft[]>([])
  const [token, setToken] = useState(() => sessionStorage.getItem('craftToken') || '')
  const [panel, setPanel] = useState<'login' | 'register' | 'craft' | ''>('')
  const [notice, setNotice] = useState('')
  const [busy, setBusy] = useState(false)
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    const form = new FormData(event.currentTarget)
    setBusy(true)
    setNotice('')
    try {
      const creating = panel === 'craft'
      if (creating) {
        // The form lets the user choose units; the API expects grams and litres.
        form.set('weight', toGrams(String(form.get('weight_value') ?? ''), form.get('weight_unit') as WeightUnit))
        form.set('volume', toLitres(String(form.get('volume_value') ?? ''), form.get('volume_unit') as VolumeUnit))
        for (const helper of ['weight_value', 'weight_unit', 'volume_value', 'volume_unit']) form.delete(helper)
      }
      const response = await fetch(creating ? (editing ? `/api/crafts/${editing.id}/` : '/api/crafts/') : '/api/auth/' + panel + '/', {
        method: creating && editing ? 'PATCH' : 'POST',
        headers: creating ? { Authorization: 'Token ' + token } : { 'Content-Type': 'application/json' },
        body: creating ? (form.get('image') instanceof File && (form.get('image') as File).size === 0 ? (form.delete('image'), form) : form) : JSON.stringify({ username: form.get('username'), password: form.get('password') }),
      })
      const data = await response.json()
      if (!response.ok) throw new Error(JSON.stringify(data))
      if (creating) {
        setCrafts(previous => editing ? previous.map(craft => craft.id === editing.id ? data as Craft : craft) : [...previous, data as Craft])
        setSearch('')
        setCategory('')
      } else {
        sessionStorage.setItem('craftToken', data.token)
        setToken(data.token)
      }
      setPanel('')
      setNotice(creating ? (editing ? 'Craft updated!' : 'Craft published!') : 'Signed in successfully.')
    } catch (err) {
      setNotice(err instanceof Error ? err.message : 'Request failed')
    } finally {
      setBusy(false)
    }
  }
  async function logout() {
    try {
      const response = await fetch('/api/auth/logout/', {
        method: 'POST', headers: { Authorization: 'Token ' + token },
      })
      if (!response.ok && response.status !== 401) throw new Error('Logout failed; please retry.')
      sessionStorage.removeItem('craftToken')
      setToken('')
      setMineOnly(false)
      setPanel('')
      setNotice('Signed out.')
    } catch (err) {
      setNotice(err instanceof Error ? err.message : 'Logout failed')
    }
  }

  async function deleteCraft(craft: Craft) {
    if (!window.confirm('Delete ' + craft.name + '?')) return
    try {
      const response = await fetch('/api/crafts/' + craft.id + '/', {
        method: 'DELETE', headers: { Authorization: 'Token ' + token },
      })
      if (!response.ok) throw new Error('Could not delete craft')
      setCrafts(previous => previous.filter(item => item.id !== craft.id))
      if (detailId === craft.id) openDetail(null)
      setNotice('Craft deleted.')
    } catch (err) {
      setNotice(err instanceof Error ? err.message : 'Request failed')
    }
  }

  // Detail page state is kept in the URL (?craft=<id>) so the page can be linked and the back button works.
  const [detailId, setDetailId] = useState(() => Number(new URLSearchParams(window.location.search).get('craft')) || null)
  useEffect(() => {
    const onPopState = () => setDetailId(Number(new URLSearchParams(window.location.search).get('craft')) || null)
    window.addEventListener('popstate', onPopState)
    return () => window.removeEventListener('popstate', onPopState)
  }, [])
  function openDetail(id: number | null) {
    window.history.pushState(null, '', id ? '?craft=' + id : window.location.pathname)
    setDetailId(id)
  }
  function startEdit(craft: Craft) {
    setEditing(craft)
    setPartRows(craft.parts.map(part => ({ ...part, weight: part.weight === null ? '' : String(part.weight), weightUnit: 'g', volume: part.volume ?? '', volumeUnit: 'L' })))
    setLatitude(String(craft.latitude ?? ''))
    setLongitude(String(craft.longitude ?? ''))
    setNotice('')
    setPanel('craft')
  }

  const [mineOnly, setMineOnly] = useState(false)
  const [search, setSearch] = useState('')
  const [category, setCategory] = useState('')
  const [material, setMaterial] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    const controller = new AbortController()
    async function loadCrafts() {
      try {
        const response = await fetch('/api/crafts/', { headers: token ? { Authorization: 'Token ' + token } : {}, signal: controller.signal })
        if (response.status === 401 && token && !controller.signal.aborted) {
          sessionStorage.removeItem('craftToken')
          setToken('')
          setPanel('')
          setNotice('Session expired. Please log in again.')
          return
        }

        if (!response.ok) {
          throw new Error('Could not load crafts')
        }

        const data: Craft[] = await response.json()
        if (!controller.signal.aborted) { setCrafts(data); setError('') }
      } catch {
        if (!controller.signal.aborted) setError('Failed to connect to Django API')
      } finally {
        if (!controller.signal.aborted) setLoading(false)
      }
    }

    loadCrafts()
    return () => controller.abort()
  }, [token])

  useEffect(() => {
    fetch('/api/crafts/categories/')
      .then(response => { if (!response.ok) throw new Error('Category request failed'); return response.json() })
      .then((data: string[]) => setCategories(data))
      .catch(() => setNotice('Could not load categories.'))
  }, [panel])

  async function suggestCategory() {
    try {
      const response = await fetch('/api/crafts/categories/suggest/', {
        method: 'POST',
        headers: { Authorization: 'Token ' + token, 'Content-Type': 'application/json' },
        body: JSON.stringify({ name: suggestion.trim() }),
      })
      const data = await response.json()
      if (!response.ok) throw new Error(JSON.stringify(data))
      if (data.approved) setCategories(previous => [...new Set([...previous, data.name as string])].sort())
      setNotice(data.approved ? 'Category is already available.' : 'Category submitted for administrator approval.')
      setSuggestion('')
    } catch (err) {
      setNotice(err instanceof Error ? err.message : 'Suggestion failed')
    }
  }
  const demoAvailable = useDemoVideoAvailable()
  const [demoOpen, setDemoOpen] = useState<boolean | null>(null)
  const showDemo = demoAvailable && (demoOpen ?? shouldShowDemoAtStartup())
  const visibleCrafts = crafts.filter(craft =>
    craft.latitude !== null &&
    craft.longitude !== null &&
    (!token || !mineOnly || craft.can_edit) &&
    matchesSearch(craft, search) &&
    matchesMaterial(craft, material) &&
    (!category || craft.category === category)
  )

  return (
    <div className="app">
      <header className="header">
        <h1>🌍 Local Craft Discovery Guide</h1>
        <p>Discover handmade crafts around the world</p>
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px', marginTop: '12px', alignItems: 'center' }}>
          <input aria-label="Search crafts by name, place, material, tag or part" placeholder="Search crafts, places, tags..." type="search"
            value={search} onChange={event => setSearch(event.target.value)}
            style={{ padding: '8px', flex: '1 1 180px', minWidth: 0 }} />
          <select aria-label="Filter by category" value={category}
            onChange={event => setCategory(event.target.value)} style={{ padding: '8px', maxWidth: '100%' }}>
            <option value="">All categories</option>
            {categories.map(item => <option key={item} value={item}>{item}</option>)}
          </select>
          <input aria-label="Filter by material, including the materials of parts" placeholder="Material, e.g. silk" type="search"
            value={material} onChange={event => setMaterial(event.target.value)}
            style={{ padding: '8px', flex: '0 1 170px', minWidth: 0 }} />
          <button type="button" onClick={() => { setSearch(''); setMaterial(''); setCategory(''); setMineOnly(false) }}>Clear filters</button>
          <span role="status">{loading ? 'Loading crafts...' : error ? error : visibleCrafts.length === 0 ? 'No matching crafts on the map' : visibleCrafts.length + ' crafts on the map'}</span>
        </div>
        <div className="account-controls">
          {token ? <>
            <button onClick={() => { setEditing(null); setPartRows([]); setLatitude(''); setLongitude(''); setPanel('craft'); setNotice('') }}>Add a craft</button>
            <button aria-pressed={mineOnly} onClick={() => setMineOnly(value => !value)}>{mineOnly ? 'Show all crafts' : 'My crafts'}</button>
            <button onClick={() => void logout()}>Log out</button>
          </> : <>
            <button onClick={() => { setPanel('login'); setNotice('') }}>Log in</button>
            <button onClick={() => { setPanel('register'); setNotice('') }}>Register</button>
          </>}
          {demoAvailable && <button type="button" onClick={() => setDemoOpen(true)}>▶ Demo video</button>}
          <span role="status">{notice}</span>
        </div>
      </header>
      {showDemo && <DemoVideoModal onClose={() => setDemoOpen(false)} />}
      {panel && <section className="form-panel">
        <form className={panel === 'craft' ? 'craft-form' : ''} key={panel + (editing && panel === 'craft' ? editing.id : '')} onSubmit={submit}>
          <h2>{panel === 'craft' ? (editing ? 'Edit craft' : 'Add a craft') : panel === 'login' ? 'Log in' : 'Register'}</h2>
          {panel === 'craft' ? <>
            <p className="form-intro">Fields marked * are required. You can edit the craft after publishing.</p>

            <fieldset className="form-section">
              <legend><span>1</span> What is it?</legend>
              <label>Name *<input name="name" defaultValue={editing?.name} required maxLength={200} placeholder="e.g. Avanos red clay pottery" /></label>
              <label>Description *
                <small>What the craft is, what it is used for and why it is special.</small>
                <textarea name="description" rows={4} defaultValue={editing?.description} required /></label>
              <label>Category *<select name="category" defaultValue={editing?.category ?? ''} required>
                <option value="">Select a category</option>
                {categories.map(item => <option key={item} value={item}>{item}</option>)}
              </select></label>
              <div className="suggest-row">
                <label>Missing category? Suggest one
                  <small>A moderator reviews new categories before they appear in the list.</small>
                  <input value={suggestion} maxLength={100} onChange={event => setSuggestion(event.target.value)} placeholder="e.g. Clothing" /></label>
                <button type="button" disabled={!suggestion.trim()} onClick={() => void suggestCategory()}>Suggest</button>
              </div>
              <label>Tags
                <small>Comma separated keywords that help people find it.</small>
                <input name="tag_names" maxLength={510} defaultValue={editing?.tags.join(', ')} placeholder="handmade, traditional" /></label>
            </fieldset>

            <fieldset className="form-section">
              <legend><span>2</span> Where does it come from?</legend>
              <label>Region or town *
                <small>The public place where the craft is made. Do not enter a private address.</small>
                <input name="location" defaultValue={editing?.location} required maxLength={200} placeholder="e.g. Avanos, Nevşehir, Turkey" /></label>
              <p className="field-help">Click the map to place an approximate pin (rounded to about 1 km).</p>
              <MapContainer center={editing && editing.latitude !== null && editing.longitude !== null ? [editing.latitude, editing.longitude] : [38, 25]} zoom={editing ? 6 : 3} minZoom={1}
                maxBounds={[[-85, -180], [85, 180]]}
                style={{ height: 240, width: '100%', borderRadius: 8 }}>
                <TileLayer noWrap attribution="&copy; OpenStreetMap contributors"
                  url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
                <LocationPicker onSelect={(lat, lng) => { setLatitude(lat); setLongitude(lng) }} />
                {latitude !== '' && longitude !== '' &&
                  Number.isFinite(Number(latitude)) && Number.isFinite(Number(longitude)) &&
                  Math.abs(Number(latitude)) <= 85 && Math.abs(Number(longitude)) <= 180 &&
                  <Marker position={[Number(latitude), Number(longitude)]} />}
              </MapContainer>
              <div className="field-row">
                <label>Latitude *<input name="latitude" type="number" step="any" min="-85" max="85" required value={latitude} onChange={event => setLatitude(event.target.value)} /></label>
                <label>Longitude *<input name="longitude" type="number" step="any" min="-180" max="180" required value={longitude} onChange={event => setLongitude(event.target.value)} /></label>
              </div>
            </fieldset>

            <fieldset className="form-section">
              <legend><span>3</span> How is it made?</legend>
              <label>Materials *<input name="materials" defaultValue={editing?.materials} required maxLength={200} placeholder="e.g. Red clay, natural pigments" /></label>
              <label>Production process
                <small>The main steps, tools and techniques.</small>
                <textarea name="production_process" rows={4} defaultValue={editing?.production_process} /></label>
              <div className="parts-editor">
                <strong>Parts</strong>
                <small>If the craft has parts made of different materials, such as a wooden body with shell inlay, list each part. Weight and volume are optional; choose the unit.</small>
                {partRows.map((part, index) => (
                  <div className="part-row" key={index}>
                    <input aria-label={'Part ' + (index + 1) + ' name'} placeholder="Part, e.g. Body" maxLength={100} value={part.name}
                      onChange={event => setPartRows(rows => rows.map((row, i) => i === index ? { ...row, name: event.target.value } : row))} />
                    <input aria-label={'Part ' + (index + 1) + ' materials'} placeholder="Materials, e.g. Walnut wood" maxLength={200} value={part.materials}
                      onChange={event => setPartRows(rows => rows.map((row, i) => i === index ? { ...row, materials: event.target.value } : row))} />
                    <span className="unit-input">
                      <input aria-label={'Part ' + (index + 1) + ' weight'} placeholder="Weight" type="number" min="0" step="any" value={part.weight}
                        onChange={event => setPartRows(rows => rows.map((row, i) => i === index ? { ...row, weight: event.target.value } : row))} />
                      <select aria-label={'Part ' + (index + 1) + ' weight unit'} value={part.weightUnit}
                        onChange={event => setPartRows(rows => rows.map((row, i) => i === index ? { ...row, weightUnit: event.target.value as WeightUnit } : row))}>
                        <option value="g">g</option><option value="kg">kg</option>
                      </select>
                    </span>
                    <span className="unit-input">
                      <input aria-label={'Part ' + (index + 1) + ' volume'} placeholder="Volume" type="number" min="0" step="any" value={part.volume}
                        onChange={event => setPartRows(rows => rows.map((row, i) => i === index ? { ...row, volume: event.target.value } : row))} />
                      <select aria-label={'Part ' + (index + 1) + ' volume unit'} value={part.volumeUnit}
                        onChange={event => setPartRows(rows => rows.map((row, i) => i === index ? { ...row, volumeUnit: event.target.value as VolumeUnit } : row))}>
                        <option value="ml">ml</option><option value="L">L</option>
                      </select>
                    </span>
                    <button type="button" aria-label={'Remove part ' + (index + 1)} onClick={() => setPartRows(rows => rows.filter((_, i) => i !== index))}>✕</button>
                  </div>
                ))}
                <button type="button" className="add-part" disabled={partRows.length >= 20}
                  onClick={() => setPartRows(rows => [...rows, { name: '', materials: '', weight: '', weightUnit: 'g', volume: '', volumeUnit: 'L' }])}>+ Add a part</button>
                <input type="hidden" name="parts_json" value={JSON.stringify(partRows.map(row => ({
                  name: row.name, materials: row.materials,
                  weight: toGrams(row.weight, row.weightUnit), volume: toLitres(row.volume, row.volumeUnit),
                })))} />
              </div>
              <div className="field-row">
                <label>Weight (optional)<span className="unit-input">
                  <input name="weight_value" defaultValue={editing?.weight ?? ''} type="number" min="0" step="any" />
                  <select name="weight_unit" aria-label="Weight unit" defaultValue="g"><option value="g">g</option><option value="kg">kg</option></select>
                </span></label>
                <label>Volume (optional)<span className="unit-input">
                  <input name="volume_value" type="number" min="0" step="any" defaultValue={editing?.volume ?? ''} />
                  <select name="volume_unit" aria-label="Volume unit" defaultValue="L"><option value="ml">ml</option><option value="L">L</option></select>
                </span></label>
              </div>
            </fieldset>

            <fieldset className="form-section">
              <legend><span>4</span> Photo</legend>
              <label>Upload a photo
                <small>JPG or PNG, up to 5 MB. Use your own photo or one you may share.</small>
                <input name="image" type="file" accept="image/*" /></label>
            </fieldset>
          </> : <>
            <label>Username<input name="username" required autoComplete="username" /></label>
            <label>Password<input name="password" type="password" required autoComplete={panel === 'login' ? 'current-password' : 'new-password'} /></label>
          </>}
          {notice && <p role="status">{notice}</p>}
          <div className="form-actions">
            <button disabled={busy} type="button" onClick={() => setPanel('')}>Cancel</button>
            <button className="primary" disabled={busy} type="submit">{busy ? 'Please wait...' : panel === 'craft' ? (editing ? 'Save changes' : 'Publish craft') : 'Continue'}</button>
          </div>
        </form>
      </section>}

      {detailId !== null && <CraftDetail
        craft={crafts.find(item => item.id === detailId)}
        loading={loading}
        canEdit={Boolean(token) && Boolean(crafts.find(item => item.id === detailId)?.can_edit)}
        onBack={() => openDetail(null)}
        onEdit={startEdit}
        onDelete={craft => void deleteCraft(craft)}
      />}
      {detailId === null && <main className="map-wrapper">
        <MapContainer
          center={[38, 25]}
          zoom={4}
          minZoom={1}
          maxBounds={[[-85, -180], [85, 180]]}
          maxBoundsViscosity={1}
          style={{ height: '100%', width: '100%' }}
        >
          <TileLayer
            noWrap={true}
            attribution='&copy; OpenStreetMap contributors'
            url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          />

          {visibleCrafts.map(craft => (
              <Marker
                key={craft.id}
                position={[craft.latitude!, craft.longitude!]}
              >
                <Tooltip direction="top" offset={[0, -36]} opacity={1}>
                  <div className="craft-tooltip">
                    {craft.image && <img src={craft.image} alt="" onError={hideBrokenImage} />}
                    <strong>{craft.name}</strong>
                  </div>
                </Tooltip>
                <Popup maxWidth={240} autoPanPadding={[24, 24]}>
                  <div className="craft-popup">
                    <h3>{craft.name}</h3>
                    {craft.image && <img src={craft.image} alt={craft.name} className="craft-popup-image" onError={hideBrokenImage} />}
                    <p>📍 {craft.location}</p>
                    <p><small>{craft.category}</small></p>
                    <button type="button" onClick={() => openDetail(craft.id)}>View details</button>
                  </div>
                </Popup>
              </Marker>
            ))}
        </MapContainer>

        {loading && <div className="map-status">Loading crafts...</div>}
        {error && <div className="map-status">{error}</div>}
      </main>}
    </div>
  )
}

export default App
