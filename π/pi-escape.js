#!/usr/bin/env node
'use strict';

// Checks for pi-escape.md. Every coordinate is an integer until comparisons end.
const assert = require('node:assert/strict');
const { checkedPrefix } = require('./pi-circle-stream');

function longest(n, valid) {
  let start = 0, length = 0, forced = 0, after = 0;
  for (let i = 0; i < n; i++) {
    if (!valid(i, i+1)) throw new Error(`invalid singleton at ${i}`);
    let j = i + 1;
    while (j < n && valid(i, j+1)) j++;
    if (j-i > length) {
      start = i;
      length = j-i;
    }
    // Earliest disjoint prefix that no rule can fit perfectly.
    if (i === after && j < n) {
      forced++;
      after = j+1;
    }
  }
  return { start, length, forced };
}

function rulesFit(tails, digits, lo, hi, cuts) {
  const sorted = Array.from({length: hi-lo}, (_, j) => lo+j);
  sorted.sort((a, b) => tails[a+1]-tails[b+1]);
  let changes = 0;
  for (let i = 1; i < sorted.length; i++) {
    if (digits[sorted[i]] !== digits[sorted[i-1]]) changes++;
  }
  return changes <= cuts;
}

function optimal(sequence) {
  const constant = new Uint32Array(10);
  const one = new Uint32Array(10);
  const two = new Uint32Array(10);
  const split = new Uint32Array(10);
  const same2 = new Uint32Array(10);
  const same5 = new Uint32Array(10);
  // Keep the longest matching subsequence ending at each digit. Skip all
  // mismatches; cutting in the skipped gaps realizes any feasible subsequence.
  for (const d of sequence) {
    let c = 0, a = 0, c2 = 0, c5 = 0, both = 0;
    for (let j = 0; j < 10; j++) {
      c = Math.max(c, constant[j]);
      a = Math.max(a, one[j]);
      if (j % 2 === d % 2) {
        c2 = Math.max(c2, constant[j]);
        both = Math.max(both, same5[j]);
      }
      if (j % 5 === d % 5) {
        c5 = Math.max(c5, constant[j]);
        both = Math.max(both, same2[j]);
      }
    }
    // Both residues can change at the same cut, with no middle observation.
    split[d] = 1 + Math.max(split[d], both, c);
    same2[d] = 1 + Math.max(same2[d], c2);
    same5[d] = 1 + Math.max(same5[d], c5);
    one[d] = 1 + Math.max(one[d], c);
    two[d] = 1 + Math.max(two[d], a);
    constant[d]++;
  }
  return [constant, one, two, split].map(row => Math.max(...row));
}

function checkOptimal() {
  const alphabet = [0, 1, 5, 6], size = 5;
  for (let id = 0; id < alphabet.length**size; id++) {
    const seq = Array.from({length: size}, (_, i) => alphabet[(id >> (2*i)) & 3]);
    const best = [0, 0, 0, 0];
    for (let mask = 1; mask < 1 << size; mask++) {
      const keep = seq.filter((_, i) => mask & (1 << i));
      const changes = m => keep.slice(1).filter((x, i) => x % m !== keep[i] % m).length;
      for (let i = changes(10); i <= 2; i++) best[i] = Math.max(best[i], keep.length);
      if (changes(2) <= 1 && changes(5) <= 1) best[3] = Math.max(best[3], keep.length);
    }
    assert.deepEqual(optimal(seq), best);
  }
  console.log(`${alphabet.length**size} exhaustive cut checks`);
}

function piExamples() {
  const n = 1_000_000, scale = 10**15;
  const digits = checkedPrefix(n+15);
  const tails = new Float64Array(n+1);
  let value = Number(digits.slice(0, 15));
  for (let i = 0; i <= n; i++) {
    if (i) value = (value % (scale/10))*10 + Number(digits[i+14]);
    tails[i] = value;
  }
  const order = Uint32Array.from({length: n}, (_, i) => i);
  order.sort((a, b) => tails[a+1]-tails[b+1]);
  for (let i = 1; i < n; i++) assert.notEqual(tails[order[i]+1], tails[order[i-1]+1]);
  const sequence = Uint8Array.from(order, i => Number(digits[i]));
  console.log('maximum hits (constant, one, two, split):', optimal(sequence));
  for (const k of [1, 2, 10]) {
    const width = 10**(15-k);
    const test = margin => longest(n, (lo, hi) => {
      let min = 0, max = 0;
      for (let j = lo+1; j < hi; j++) {
        let d = tails[j]-tails[lo];
        if (d > scale/2) d -= scale;
        if (d < -scale/2) d += scale;
        min = Math.min(min, d);
        max = Math.max(max, d);
      }
      return max-min < width+margin;
    });
    const result = test(0);
    assert.deepEqual(result, test(1), 'increase coordinate precision');
    console.log(`arc 10^-${k}`, result);
  }
  for (const cuts of [1, 2]) {
    const result = longest(n, (lo, hi) => rulesFit(tails, digits, lo, hi, cuts));
    console.log(`${cuts} cuts`, result, digits.slice(result.start, result.start+result.length));
  }
}

function phaseSlips() {
  let cases = 0;
  for (let k = 2; k <= 8; k++) {
    for (let r = 2; r <= k; r++) {
      const d = 10n**BigInt(r)-1n;
      const width = 10n**BigInt(k);
      const positions = [9*r+1, 65*r+2, 470*r+3];
      const end = positions.at(-1);
      const scale = 10n**BigInt(end);
      const mod = d*scale;
      let x = scale;
      for (const b of positions) x -= 9n*10n**BigInt(end-b);
      let outside = 0;
      for (let n = 0; n < end; n++) {
        const j = positions.findIndex(b => b > n);
        const center = 10n**BigInt((n-j)%r)*scale;
        const gap = center-x;
        assert(gap > 0n && gap < scale);
        const miss = gap*width > mod;
        assert.equal(miss, positions[j]-n <= k-r);
        if (miss) outside++;
        x = x*10n % mod;
      }
      assert.equal(outside, positions.length*(k-r));
      cases++;
    }
  }
  console.log(`${cases} finite phase-slip controls`);
}

phaseSlips();
checkOptimal();
piExamples();
