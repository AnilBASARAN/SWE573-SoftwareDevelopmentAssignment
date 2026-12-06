// Unit tests for the craft search (FR-02). Run with: npm test (Node's built-in test runner).
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { matchesMaterial, matchesSearch, normalize } from '../src/search.ts'
import type { Craft } from '../src/types.ts'

const craft = (overrides: Partial<Craft>): Craft => ({
  id: 1, name: '', description: '', category: '', location: '', materials: '', weight: null, volume: null,
  production_process: '', can_edit: false, owner: null, tags: [], parts: [], image: null, latitude: 40, longitude: 29,
  ...overrides,
})

const iznik = craft({ name: 'İznik Tile Panel', category: 'Ceramics', location: 'İznik, Bursa, Turkey', materials: 'Quartz fritware', tags: ['ottoman'] })
const box = craft({
  name: 'Mother-of-Pearl Inlaid Box', category: 'Woodwork', location: 'Istanbul, Turkey', materials: 'Walnut wood, mother-of-pearl',
  parts: [{ name: 'Hinges', materials: 'Brass', weight: 35, volume: null }],
})
const kutahya = craft({ name: 'Kütahya Hand-Painted Tile', location: 'Kütahya, Turkey', description: 'Painted in cobalt blue' })

test('normalize is Turkish-aware and accent-insensitive', () => {
  assert.equal(normalize('İznik'), 'iznik')
  assert.equal(normalize('ISTANBUL'), 'istanbul')
  assert.equal(normalize('  Kütahya   Çini  '), 'kutahya cini')
})

test('search finds crafts regardless of Turkish letters, accents and case', () => {
  assert.ok(matchesSearch(iznik, 'iznik'))
  assert.ok(matchesSearch(iznik, 'İZNİK'))
  assert.ok(matchesSearch(kutahya, 'kutahya'))
  assert.ok(matchesSearch(box, 'istanbul'))
})

test('search covers tags, description and parts', () => {
  assert.ok(matchesSearch(iznik, 'ottoman'))
  assert.ok(matchesSearch(kutahya, 'cobalt'))
  assert.ok(matchesSearch(box, 'brass'))
  assert.ok(matchesSearch(box, 'hinges'))
})

test('every word of the query must match', () => {
  assert.ok(matchesSearch(box, 'walnut istanbul'))
  assert.ok(!matchesSearch(box, 'walnut bursa'))
  assert.ok(matchesSearch(box, '   '))
})

test('material filter checks the craft and its parts only', () => {
  assert.ok(matchesMaterial(box, 'walnut'))
  assert.ok(matchesMaterial(box, 'brass'))
  assert.ok(!matchesMaterial(box, 'istanbul'))
  assert.ok(!matchesMaterial(iznik, 'brass'))
  assert.ok(matchesMaterial(iznik, ''))
})
