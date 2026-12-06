// Unit tests for weight and volume unit conversion. Run with: npm test
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { toGrams, toLitres } from '../src/units.ts'

test('weight is converted to whole grams', () => {
  assert.equal(toGrams('2.5', 'kg'), '2500')
  assert.equal(toGrams('350', 'g'), '350')
  assert.equal(toGrams('0.0004', 'kg'), '0')
})

test('volume is converted to litres with 3 decimals', () => {
  assert.equal(toLitres('750', 'ml'), '0.75')
  assert.equal(toLitres('1.5', 'L'), '1.5')
  assert.equal(toLitres('1', 'ml'), '0.001')
})

test('empty measurements stay empty because they are optional', () => {
  assert.equal(toGrams('', 'kg'), '')
  assert.equal(toLitres('  ', 'ml'), '')
})
