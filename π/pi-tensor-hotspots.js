#!/usr/bin/env node
'use strict';

// Exact finite checks for pi-tensor-hotspots.md.
const assert = require('node:assert/strict');
const { checkedPrefix } = require('./pi-circle-stream');

function minCells(counts, target) {
  const sorted = [...counts].sort((a, b) => b - a);
  let total = 0;
  for (let j = 0; j < sorted.length; j++) {
    total += sorted[j];
    if (total >= target) return j + 1;
  }
  throw new Error('insufficient mass');
}

// Half-open arcs may cross zero. Rounding down each point to a mesh changes
// pair differences by strictly less than one mesh unit.
function arcPeak(points, scale, width) {
  const n = points.length;
  let lower = 0, upper = 0, left = 0, right = 0;
  for (let i = 0; i < n; i++) {
    const end = points[i] + width;
    const at = j => points[j % n] + (j >= n ? scale : 0);
    while (left < i+n && at(left) < end) left++;
    right = Math.max(right, left);
    while (right < i+n && at(right) <= end) right++;
    lower = Math.max(lower, left-i);
    upper = Math.max(upper, right-i);
  }
  return [lower, upper];
}

function checkArcs() {
  for (let mask = 1; mask < 1 << 10; mask++) {
    const points = Array.from({ length: 10 }, (_, i) => i).filter(i => mask & (1 << i));
    const brute = width => Math.max(...points.map(a =>
      points.filter(x => (x-a+10) % 10 < width).length));
    for (let width = 1; width < 10; width++) {
      assert.deepEqual(arcPeak(points, 10, width), [brute(width), brute(width+1)]);
    }
  }
  console.log('9207 finite circle tests, including wrap-around');
}

function checkPeriodicCore() {
  let cases = 0;
  for (let k = 1; k <= 5; k++) {
    const length = 3*k + 2;
    for (let i = 0; i < 2**length; i++) {
      const word = i.toString(2).padStart(length, '0');
      const blocks = Array.from({ length: length-k+1 }, (_, j) => word.slice(j, j+k));
      let separated = false;
      for (let j = 0; j+k < blocks.length; j++) {
        if (new Set(blocks.slice(j, j+k+1)).size === k+1) {
          separated = true;
          break;
        }
      }
      if (separated) continue;
      const core = word.slice(k, length-k);
      assert(Array.from({ length: k }, (_, j) => j+1)
        .some(p => core.slice(p) === core.slice(0, -p)));
      cases++;
    }
  }
  console.log(`${cases} binary strings without a separated run: periodic core checked`);
}

function checkTwoPlaces() {
  // All matrices are scaled by 10^b. The two exact rank-one lifts differ.
  for (let b = 1n; b <= 8n; b++) {
    const d = 10n**b;
    const common = [d, 1n, 0n, d];
    for (const p of [2n, 5n]) {
      const row = p === 2n ? 1n : 1n + p**b;
      const z = [d, 1n, row*d*d, row*d];
      assert.equal(z[0]*z[3] - z[1]*z[2], 0n);
      assert(z.every((v, i) => (common[i] - v) % (d*p**b) === 0n));
    }
    const identity = [d, 0n, 0n, d];
    assert.equal(common.reduce((s, v, i) => s + (v-identity[i])**2n, 0n), 1n);
  }
  console.log('Rank-one lifts at 2 and 5 checked for precisions 1..8');
}

// Count identical tensor columns by multiplicity, never building a dense power.
function halfPower(counts, power) {
  const groups = new Map();
  for (const x of counts) groups.set(x, (groups.get(x) || 0n) + 1n);
  let types = new Map([[1n, 1n]]);
  for (let i = 0; i < power; i++) {
    const next = new Map();
    for (const [weight, count] of types) {
      for (const [x, size] of groups) {
        const key = weight * BigInt(x);
        next.set(key, (next.get(key) || 0n) + count * size);
      }
    }
    types = next;
  }
  const total = BigInt(counts.reduce((a, b) => a+b)) ** BigInt(power);
  let remaining = (total+1n)/2n, used = 0n;
  for (const weight of [...types.keys()].sort((a, b) => a > b ? -1 : a < b ? 1 : 0)) {
    const count = types.get(weight);
    if (weight * count >= remaining) return used + (remaining + weight-1n) / weight;
    used += count;
    remaining -= count * weight;
  }
  throw new Error('incomplete tensor power');
}

function checkPowers() {
  for (const row of [[0, 2, 1], [1, 1, 1, 1], [3, 2, 1], [6, 1, 1, 1, 1]]) {
    let direct = [1];
    for (let j = 1; j <= 6; j++) {
      direct = direct.flatMap(x => row.map(y => x*y));
      const target = Math.ceil(direct.reduce((a, b) => a+b)/2);
      assert.equal(halfPower(row, j), BigInt(minCells(direct, target)));
    }
  }
  assert.equal(minCells([5, 3, 2], 5), 1);
  assert.equal(minCells([5, 3, 2], 6), 2);
  console.log('24 tensor powers and exact half-mass boundaries checked');
}

function checkSparse() {
  // Decimal position 1 is the first fractional digit.
  const positions = Array.from({ length: 7 }, (_, j) => 7**j);
  const n = positions.at(-1);
  const data = Array.from({ length: n+20 }, (_, i) => positions.includes(i+1) ? '1' : '0').join('');
  for (let k = 1; k <= 20; k++) {
    const counts = new Map();
    for (let i = 0; i < n; i++) {
      const w = data.slice(i, i+k);
      counts.set(w, (counts.get(w) || 0) + 1);
    }
    const sorted = [...counts.values()].sort((a, b) => b-a);
    for (let r = 1; r <= k; r++) {
      const outside = n - sorted.slice(0, r).reduce((a, b) => a+b);
      assert(outside <= (k+1-r)*positions.length + k);
    }
  }
  console.log('Sparse control: 210 hotspot escape bounds checked');
}

function checkPi() {
  const n = 1_000_000, precision = 15, scale = 10**precision;
  const digits = checkedPrefix(n + precision - 1);
  const points = new Float64Array(n);
  let value = Number(digits.slice(0, precision));
  for (let i = 0; i < n; i++) {
    if (i) value = (value % (scale/10)) * 10 + Number(digits[i+precision-1]);
    points[i] = value;
  }
  points.sort();
  assert(Number.isSafeInteger(2*scale));
  console.log('k  grid_peak  arc_peak  half_cells  rank_lower  half_power_k');
  for (let k = 1; k <= 10; k++) {
    const width = 10**(precision-k);
    const counts = [];
    let last = -1, peak = 0;
    for (const v of points) {
      const cell = Math.floor(v/width);
      if (cell !== last) counts.push(0);
      last = cell;
      peak = Math.max(peak, ++counts[counts.length-1]);
    }
    const [lower, upper] = arcPeak(points, scale, width);
    assert.equal(lower, upper, `arc unresolved at k=${k}`);
    assert(peak <= lower && upper <= 2*peak);
    const half = minCells(counts, n/2);
    // Equal counts can be grouped before taking the tensor product.
    const power = halfPower(counts, k);
    console.log(k, peak, lower, half, Math.ceil(15*half/32), power.toString());
  }
}

checkArcs();
checkPeriodicCore();
checkTwoPlaces();
checkPowers();
checkSparse();
checkPi();
