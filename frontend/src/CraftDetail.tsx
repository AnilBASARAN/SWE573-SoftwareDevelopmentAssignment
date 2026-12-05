import { MapContainer, Marker, TileLayer } from 'react-leaflet'
import { hideBrokenImage } from './hideBrokenImage'
import type { Craft } from './types'

type Props = {
  craft: Craft | undefined
  loading: boolean
  canEdit: boolean
  onBack: () => void
  onEdit: (craft: Craft) => void
  onDelete: (craft: Craft) => void
}

// Craft detail page, following wireframe 2 ("Craft Details") in docs/wireframes.md.
function CraftDetail({ craft, loading, canEdit, onBack, onEdit, onDelete }: Props) {
  if (!craft) {
    return (
      <main className="detail-page">
        <button type="button" onClick={onBack}>← Back to map</button>
        <p>{loading ? 'Loading craft...' : 'This craft does not exist or was deleted.'}</p>
      </main>
    )
  }

  const hasLocation = craft.latitude !== null && craft.longitude !== null

  return (
    <main className="detail-page">
      <button type="button" onClick={onBack}>← Back to map</button>
      <article className="detail-layout">
        <div className="detail-main">
          {craft.image && <img className="detail-photo" src={craft.image} alt={craft.name} onError={hideBrokenImage} />}
          <h2>{craft.name}</h2>
          <p className="detail-meta">
            <span className="detail-chip">{craft.category}</span>
            <span>📍 {craft.location}</span>
            {craft.owner && <span>Added by {craft.owner}</span>}
          </p>
          <h3>About this craft</h3>
          <p>{craft.description}</p>
          {craft.production_process && <>
            <h3>How it is made</h3>
            <p>{craft.production_process}</p>
          </>}
          {craft.parts.length > 0 && <>
            <h3>Parts</h3>
            <table className="parts-table">
              <thead><tr><th>Part</th><th>Materials</th><th>Weight</th><th>Volume</th></tr></thead>
              <tbody>
                {craft.parts.map((part, index) => <tr key={index}>
                  <td>{part.name}</td>
                  <td>{part.materials || '—'}</td>
                  <td>{part.weight === null ? '—' : part.weight + ' g'}</td>
                  <td>{part.volume === null ? '—' : part.volume + ' L'}</td>
                </tr>)}
              </tbody>
            </table>
          </>}
        </div>

        <aside className="detail-side">
          <section className="detail-card">
            <h3>Craft facts</h3>
            <dl>
              <dt>Category</dt><dd>{craft.category}</dd>
              <dt>Materials</dt><dd>{craft.materials}</dd>
              {craft.weight !== null && <><dt>Weight</dt><dd>{craft.weight} g</dd></>}
              {craft.volume !== null && <><dt>Volume</dt><dd>{craft.volume} L</dd></>}
            </dl>
            {craft.tags.length > 0 && <p className="detail-tags">
              {craft.tags.map(tag => <span key={tag} className="detail-chip">{tag}</span>)}
            </p>}
          </section>

          {hasLocation && <section className="detail-card">
            <h3>Approximate location</h3>
            <MapContainer center={[craft.latitude!, craft.longitude!]} zoom={6} scrollWheelZoom={false}
              style={{ height: 200, width: '100%' }}>
              <TileLayer noWrap attribution="&copy; OpenStreetMap contributors"
                url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />
              <Marker position={[craft.latitude!, craft.longitude!]} />
            </MapContainer>
          </section>}

          {canEdit && <section className="detail-card account-controls">
            <button type="button" onClick={() => onEdit(craft)}>Edit</button>
            <button type="button" onClick={() => onDelete(craft)}>Delete</button>
          </section>}
        </aside>
      </article>
    </main>
  )
}

export default CraftDetail
