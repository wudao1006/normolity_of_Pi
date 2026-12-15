#!/usr/bin/env node
'use strict';

const assert = require('node:assert/strict');
const { checkedPrefix } = require('./pi-circle-stream');

function turns(digits, base) {
  return digits.slice(1).map((x, i) => (x - digits[i] + base) % base);
}

// Each column is a histogram on the circle, with an arbitrary common origin.
function columns(steps, k, base, start) {
  const zero = () => Array(base).fill(0);
  const out = zero();
  const incoming = zero();
  const rows = new Map();
  let a = 0;
  for (let i = 0; i + k - 1 <= steps.length; i++) {
    const r = steps.slice(i, i + k - 1).join('');
    if (!rows.has(r)) rows.set(r, zero());
    rows.get(r)[a]++;
    if (i >= start && steps[i] === steps[start]) out[a]++;
    a = (a + steps[i]) % base;
    if (i >= start && steps[i + 1] === steps[start]) incoming[a]++;
  }
  return { rows, out, incoming };
}

function cross(left, right) {
  return left.map((_, h) =>
    left.reduce((s, x, i) => s + x * right[(i + h) % left.length], 0));
}

function checkPairs(digits, steps, k, base, start, data) {
  const n = digits.length - k + 1;
  for (const [offset, column] of [data.out, data.incoming].entries()) {
    const direct = new Map([...data.rows.keys()].map(r => [r, Array(base).fill(0)]));
    for (let i = start + offset; i < n + offset; i++) {
      if (steps[i] !== steps[start]) continue;
      for (let j = 0; j < n; j++) {
        const r = steps.slice(j, j + k - 1).join('');
        direct.get(r)[(digits[j] - digits[i] + base) % base]++;
      }
    }
    for (const [r, row] of data.rows) assert.deepEqual(cross(column, row), direct.get(r));
  }
}

function recover({ rows, out, incoming }) {
  // Contract only the two relative tables, before inspecting individual starts.
  const result = new Map();
  for (const [r, row] of rows) {
    const plus = cross(out, row);
    const minus = cross(incoming, row);
    result.set(r, plus.map((x, h) => x - minus[h]));
  }
  return result;
}

function check(digits, k, base, steps = turns(digits, base)) {
  const n = digits.length - k + 1;
  const start = steps[0] !== steps[n] ? 0 : 1;
  assert(start < n && steps[start] !== steps[n]);
  assert(Number.isSafeInteger(n * n));
  const data = columns(steps, k, base, start);
  if (digits.length === 7) checkPairs(digits, steps, k, base, start, data);
  const recovered = recover(data);
  const expected = new Map();
  for (let i = 0; i < n; i++) {
    const word = digits.slice(i, i + k);
    const r = turns(word, base).join('');
    if (!expected.has(r)) expected.set(r, Array(base).fill(0));
    expected.get(r)[(word[0] - digits[start] + base) % base]++;
  }
  assert.deepEqual(recovered, expected);
  return recovered;
}

function audit() {
  // rho = cos(pi/10) > 19/20, using sqrt(5) > 223/100.
  assert(223 ** 2 < 5 * 100 ** 2);
  assert((1000 + 2 * 223) * 400 > 1600 * 19 ** 2);
  for (const [a, b] of [[4n, 419n], [5n, 518n]]) {
    assert(a ** 19n * 1000n ** 20n < 10n ** 19n * b ** 20n);
  }
  assert(937n ** 100n * 2n ** 9n < 1000n ** 100n);
  for (let mask = 0; mask < 1024; mask++) {
    const sets = [new Set(), new Set()];
    for (let a = 0; a < 10; a++) {
      if (mask & (1 << a)) sets[a % 2].add(a % 5);
    }
    const [lo, hi] = sets.map(s => s.size).sort((a, b) => a - b);
    assert.equal(lo === 5 && hi === 5, mask === 1023);
    if (mask !== 1023) assert(lo <= 4 && hi <= 5);
  }
  let tested = 0;
  for (const base of [2, 3]) {
    for (let i = 0; i < base ** 7; i++) {
      const digits = Array.from(i.toString(base).padStart(7, '0'), Number);
      const steps = turns(digits, base);
      for (let k = 3; k <= 6; k++) {
        if (steps[0] === steps[8 - k] && steps[1] === steps[8 - k]) continue;
        check(digits, k, base);
        tested++;
      }
    }
  }
  console.log(`Gap > 0.09; 1024 supports and ${tested} short cases checked.`);
}

function rationalAudit() {
  // 8 atan(1/3) + 4 atan(1/7). Clear the factor of 5 by shifting f places.
  const m = 1501;
  let f = 0;
  while (5 ** (f + 1) <= m) f++;
  function gcd(a, b) {
    while (b) [a, b] = [b, a % b];
    return a;
  }
  let a = 0n, b = 1n;
  for (let j = 1n; j <= m; j += 2n) {
    const u = 3n ** j, v = 7n ** j;
    const num = (j % 4n === 1n ? 1n : -1n) * (8n * v + 4n * u);
    const den = j * u * v;
    const common = gcd(b, den);
    a = a * (den / common) + num * (b / common);
    b *= den / common;
  }
  const factor = 5n ** BigInt(f);
  assert.equal(b % factor, 0n);
  b /= factor;
  a *= 2n ** BigInt(f);
  const inv = [1n, 3n, 7n, 9n].find(x => x * b % 10n === 1n);
  assert(inv);
  const length = 660;
  const scale = 10n ** BigInt(length);
  const errDen = BigInt(m + 2) * 3n ** BigInt(m + 2);
  const errNum = 12n * 10n ** BigInt(f);
  const cells = [-1n, 1n].map(s =>
    ((a % b) * errDen + s * b * errNum) * scale / (b * errDen));
  const digits = Array.from(checkedPrefix(f + length).slice(f), Number);
  for (const cell of cells) assert.equal(cell, BigInt(digits.join('')));
  let prev = a % b * 10n % b;
  const steps = [];
  for (let i = 1; i < length; i++) {
    const next = prev * 10n % b;
    steps.push(Number(((prev - next) * inv % 10n + 10n) % 10n));
    prev = next;
  }
  assert.deepEqual(steps, turns(digits, 10));
  const rows = check(digits, 10, 10, steps);
  console.log(`Rational orbit: shift ${f}, ${length} digits, ${rows.size} nine-step shapes.`);
}

audit();
rationalAudit();
const pi = Array.from(checkedPrefix(99849), Number);
for (const length of [99848, 99849]) {
  const rows = check(pi.slice(0, length), 4, 10);
  const covered = [...rows.values()].reduce((s, row) => s + row.filter(Boolean).length, 0);
  const origin = pi[0]; // Both samples end with a turn different from the first one.
  assert.notEqual((pi[length - 2] - pi[length - 3] + 10) % 10, 3);
  const absolute = Array.from({ length: 10 }, (_, a) => rows.get('145')[(a - origin + 10) % 10]);
  assert.equal(rows.size, 1000);
  assert.equal(covered, length === 99848 ? 9999 : 10000);
  assert.equal(absolute[6], length - 99848);
  const values = [...rows.values()].flat();
  assert.equal(values.filter(x => x % 25 === 0).length, 10000 - covered);
  assert.equal(values.filter(x => x && x % 10 === 0).length, 1313);
  console.log(`${length} digits: ${covered} words; 145 by start: ${absolute.join(' ')}`);
}
