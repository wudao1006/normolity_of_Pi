#!/usr/bin/env node
'use strict';

const assert = require('node:assert/strict');
const { checkedPrefix } = require('./pi-circle-stream');

function encode(digits, clocks) {
  assert.ok(clocks.length === 1 || clocks.length === 2);
  const positions = clocks.map(clock => {
    assert.equal([...clock].sort().join(''), '0123456789');
    return Array.from('0123456789', d => clock.indexOf(d));
  });
  const steps = Buffer.alloc(digits.length - 1);
  for (let i = 0; i < steps.length; i++) {
    const x = Number(digits[i]);
    const y = Number(digits[i + 1]);
    for (const p of positions) {
      steps[i] = 10 * steps[i] + (p[y] - p[x] + 10) % 10;
    }
  }
  return steps.toString('latin1');
}

function firstRepeat(text, width) {
  const seen = new Map();
  for (let i = 0; i + width <= text.length; i++) {
    const key = text.slice(i, i + width);
    const earlier = seen.get(key);
    if (earlier !== undefined) return [earlier, i];
    seen.set(key, i);
  }
  return null;
}

function threshold(text) {
  let lo = 0;
  let hi = 1;
  while (hi < text.length && firstRepeat(text, hi)) {
    lo = hi;
    hi = Math.min(text.length, 2 * hi);
  }
  while (lo + 1 < hi) {
    const mid = Math.floor((lo + hi) / 2);
    if (firstRepeat(text, mid)) lo = mid;
    else hi = mid;
  }
  const witness = firstRepeat(text, lo);
  assert.ok(witness);
  return { width: hi, witness };
}

function audit(a, b) {
  const positions = Array.from(a, x => b.indexOf(x));
  const bins = new Map();
  for (let h = 1; h < 10; h++) {
    for (let x = 0; x < 10; x++) {
      const delta = (positions[(x + h) % 10] - positions[x] + 10) % 10;
      const key = 10 * h + delta;
      bins.set(key, (bins.get(key) ?? 0) + 1);
    }
  }
  assert.equal(Math.max(...bins.values()), 2);
  const twin = [a, b];
  assert.equal(encode('0303030303', twin), encode('6969696969', twin));
  assert.notEqual(encode('0303030301', twin), encode('6969696967', twin));
  for (let n = 1; n <= 9; n++) {
    for (let i = 0; i < 2 ** n; i++) {
      const text = i.toString(2).padStart(n, '0');
      let longest = 0;
      for (let d = 1; d < n; d++) {
        let run = 0;
        for (let j = d; j < n; j++) {
          run = text[j] === text[j - d] ? run + 1 : 0;
          longest = Math.max(longest, run);
        }
      }
      assert.equal(threshold(text).width, longest + 1);
    }
  }
}

function report(name, digits, clocks) {
  const text = clocks.length ? encode(digits, clocks) : digits;
  const { width, witness: [i, j] } = threshold(text);
  const k = width + Number(clocks.length !== 0);
  const left = digits.slice(i, i + k - 1);
  const right = digits.slice(j, j + k - 1);
  if (clocks.length) assert.equal(encode(left, clocks), encode(right, clocks));
  else assert.equal(left, right);
  console.log({ name, uniqueDigitLength: k, windows: digits.length - k + 1,
    startsZeroBased: [i, j], shorterWords: [left, right] });
}

const a = '0123456789';
const b = '0192648735';
const length = Number(process.argv[2] ?? 1_000_000);
assert.ok(Number.isSafeInteger(length) && length >= 2);
audit(a, b);
const digits = checkedPrefix(length);
report('digits', digits, []);
report('single', digits, [a]);
report('twin', digits, [a, b]);
