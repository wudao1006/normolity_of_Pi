#!/usr/bin/env node
'use strict';

const assert = require('node:assert/strict');
const { binarySplit, integerSqrt, piDecimalDigits } = require('./pi-normality-probe');

function checkedPrefix(length) {
  // Consecutive partial sums of the alternating Chudnovsky series bracket its limit.
  const terms = Math.ceil(length / 14);
  const scale = 10n ** BigInt(length + 12);
  const root = integerSqrt(10005n * scale * scale);
  const digits = piDecimalDigits(length);
  const expected = BigInt('3' + digits);
  for (const n of [terms, terms + 1]) {
    const { q, t } = binarySplit(0, n);
    for (const bound of [root, root + 1n]) {
      assert.equal(426880n * q * bound / (t * 10n ** 12n), expected);
    }
  }
  return digits;
}

function* pairTotals(turns, width) {
  // Relative position on the dial, with the first digit arbitrarily set to zero.
  let position = 0;
  let pairs = 0;
  const counts = new Map();
  for (let i = 0; i + width - 1 <= turns.length; i++) {
    const route = position + turns.slice(i, i + width - 1);
    const prior = counts.get(route) || 0;
    counts.set(route, prior + 1);
    pairs += prior;
    yield pairs;
    if (i < turns.length) position = (position + Number(turns[i])) % 10;
  }
}

function audit(digits, width) {
  const turns = Array.from(digits.slice(1), (d, i) =>
    (Number(d) - Number(digits[i]) + 10) % 10).join('');
  const direct = new Set();
  const shapes = new Set();
  let shapesEnd;
  let previous = 0;
  let distinct = 0;
  let end = width;
  for (const pairs of pairTotals(turns, width)) {
    if (pairs === previous) distinct++;
    previous = pairs;
    const word = digits.slice(end - width, end);
    shapes.add(turns.slice(end - width, end - 1));
    if (shapes.size === 10 ** (width - 1)) shapesEnd ??= end;
    direct.add(word);
    assert.equal(distinct, direct.size);
    if (distinct === 10 ** width) return { width, shapesEnd, end, last: word };
    end++;
  }
  return { width, distinct, incomplete: true };
}

if (require.main === module) {
  const digits = checkedPrefix(120000);
  for (let width = 1; width <= 4; width++) console.log(audit(digits, width));
}

module.exports = { checkedPrefix };
