#!/usr/bin/env node
'use strict';

const DIGITS_PER_TERM = 14.181647462725477;
const C3_OVER_24 = 10939058860032000n;

function binarySplit(a, b) {
  if (b - a === 1) {
    if (a === 0) return { p: 1n, q: 1n, t: 13591409n };
    const k = BigInt(a);
    const p = (6n * k - 5n) * (2n * k - 1n) * (6n * k - 1n);
    const q = k * k * k * C3_OVER_24;
    let t = p * (13591409n + 545140134n * k);
    if (a % 2 === 1) t = -t;
    return { p, q, t };
  }

  const middle = Math.floor((a + b) / 2);
  const left = binarySplit(a, middle);
  const right = binarySplit(middle, b);
  return {
    p: left.p * right.p,
    q: left.q * right.q,
    t: left.t * right.q + left.p * right.t,
  };
}

function integerSqrt(value) {
  if (value < 0n) throw new RangeError('negative square root');
  if (value < 2n) return value;
  let estimate = 1n << BigInt(Math.ceil(value.toString(2).length / 2));
  while (true) {
    const next = (estimate + value / estimate) >> 1n;
    if (next >= estimate) return estimate;
    estimate = next;
  }
}

function scaledPi(decimalPlaces) {
  const guardDigits = 30;
  const workDigits = decimalPlaces + guardDigits;
  const terms = Math.ceil(workDigits / DIGITS_PER_TERM) + 1;
  const { q, t } = binarySplit(0, terms);
  const scale = 10n ** BigInt(workDigits);
  const squareRoot = integerSqrt(10005n * scale * scale);
  const value = (q * 426880n * squareRoot) / t;
  return value / (10n ** BigInt(guardDigits));
}

function continuedFraction(numerator, denominator, count) {
  const terms = [];
  while (denominator !== 0n && terms.length < count) {
    const quotient = numerator / denominator;
    terms.push(quotient);
    [numerator, denominator] = [denominator, numerator - quotient * denominator];
  }
  return terms;
}

function convergents(terms) {
  let pMinus2 = 0n;
  let pMinus1 = 1n;
  let qMinus2 = 1n;
  let qMinus1 = 0n;
  const result = [];
  for (const term of terms) {
    const p = term * pMinus1 + pMinus2;
    const q = term * qMinus1 + qMinus2;
    result.push({ p, q });
    [pMinus2, pMinus1] = [pMinus1, p];
    [qMinus2, qMinus1] = [qMinus1, q];
  }
  return result;
}

function positiveMod(value, modulus) {
  const result = value % modulus;
  return result < 0n ? result + modulus : result;
}

function leastAbsoluteResidue(value, modulus) {
  const residue = positiveMod(value, modulus);
  return residue <= modulus - residue ? residue : modulus - residue;
}

function decimalExponentFloor(value) {
  return value.toString().length - 1;
}

function log10BigInt(value) {
  if (value === 0n) return -Infinity;
  const text = (value < 0n ? -value : value).toString();
  const take = Math.min(15, text.length);
  return Math.log10(Number(text.slice(0, take))) + text.length - take;
}

function buildStableData(convergentCount, decimalPlaces) {
  const scale = 10n ** BigInt(decimalPlaces);
  const piInteger = scaledPi(decimalPlaces);
  const terms = continuedFraction(piInteger, scale, convergentCount + 5);
  const values = convergents(terms);
  let stableLength = 1;
  for (let index = 1; index + 1 < Math.min(values.length, convergentCount); index += 1) {
    if ((values[index].q * values[index + 1].q).toString().length >= decimalPlaces - 5) break;
    stableLength = index + 2;
  }
  return { values, stableLength };
}

function lessBound(left, right) {
  if (right === null) return true;
  return left.numerator * right.denominator < right.numerator * left.denominator;
}

function describe(candidate) {
  const logBound = log10BigInt(candidate.numerator) - log10BigInt(candidate.denominator);
  const logResidue = candidate.residue === 0n
    ? -Infinity
    : log10BigInt(candidate.residue) - log10BigInt(candidate.q);
  const logApproximation = log10BigInt(candidate.coefficient)
    - log10BigInt(candidate.denominator);
  return [
    `j=${candidate.index}`,
    `a=${candidate.target}`,
    `n=${candidate.exponent}`,
    `digits(q)=${candidate.q.toString().length}`,
    `log10(bound)<${logBound.toFixed(6)}`,
    `log10(residue/q)=${Number.isFinite(logResidue) ? logResidue.toFixed(6) : '-inf'}`,
    `log10(Q/(q*qnext))=${logApproximation.toFixed(6)}`,
  ].join(' | ');
}

function search(
  convergentCount,
  decimalPlaces,
  targets,
  blockSize,
  minimumExponentRatio,
  indexStride,
) {
  const { values, stableLength } = buildStableData(convergentCount, decimalPlaces);
  const records = new Map(targets.map((target) => [target, []]));
  const globalBest = new Map(targets.map((target) => [target, null]));
  const blockBest = new Map(targets.map((target) => [target, null]));
  const blockSummaries = new Map(targets.map((target) => [target, []]));
  let currentBlockStart = 1;
  let sampledConvergents = 0;

  function flushBlock(blockEnd) {
    if (blockEnd < currentBlockStart) return;
    for (const target of targets) {
      const candidate = blockBest.get(target);
      if (candidate !== null) {
        blockSummaries.get(target).push({
          ...candidate,
          blockStart: currentBlockStart,
          blockEnd,
        });
      }
    }
    currentBlockStart = blockEnd + 1;
  }

  for (let index = 1; index + 1 < stableLength; index += 1) {
    if (index >= currentBlockStart + blockSize) {
      flushBlock(index - 1);
      for (const target of targets) blockBest.set(target, null);
    }
    if (index % indexStride !== 0 && index + 2 < stableLength) continue;
    sampledConvergents += 1;

    const { p, q } = values[index];
    const qNext = values[index + 1].q;
    const denominator = q * qNext;
    const maximumExponent = decimalExponentFloor(denominator) - 1;
    const minimumExponent = Math.max(
      1,
      Math.floor(minimumExponentRatio * decimalExponentFloor(q)),
    );
    if (maximumExponent < minimumExponent) continue;

    let powerMod = 10n % q;
    let powerOfTen = 10n;
    for (let exponent = 1; exponent < minimumExponent; exponent += 1) {
      powerMod = (powerMod * 10n) % q;
      powerOfTen *= 10n;
    }
    const targetTerms = targets.map((target) => positiveMod(BigInt(target) * p, q));
    for (let exponent = minimumExponent; exponent <= maximumExponent; exponent += 1) {
      const pPower = (p * powerMod) % q;
      for (let targetIndex = 0; targetIndex < targets.length; targetIndex += 1) {
        const target = targets[targetIndex];
        const coefficient = powerOfTen - BigInt(target);
        if (coefficient <= 0n) continue;
        const residue = leastAbsoluteResidue(pPower - targetTerms[targetIndex], q);
        const numerator = residue * qNext + coefficient;
        const candidate = {
          index,
          target,
          exponent,
          q,
          qNext,
          residue,
          coefficient,
          numerator,
          denominator,
        };

        if (lessBound(candidate, blockBest.get(target))) blockBest.set(target, candidate);
        if (lessBound(candidate, globalBest.get(target))) {
          globalBest.set(target, candidate);
          records.get(target).push(candidate);
        }
      }
      powerMod = (powerMod * 10n) % q;
      powerOfTen *= 10n;
    }
  }
  flushBlock(stableLength - 2);

  console.log(`stable-input decimal places: ${decimalPlaces}`);
  console.log(`continued-fraction terms requested: ${convergentCount}`);
  console.log(`stable convergents searched: ${Math.max(0, stableLength - 2)}`);
  console.log(`convergent checkpoints sampled: ${sampledConvergents}`);
  console.log(`targets: ${targets.join(', ')}`);
  console.log(`block size: ${blockSize}`);
  console.log(`minimum exponent ratio n/log10(q): ${minimumExponentRatio}`);
  console.log(`convergent index stride: ${indexStride}`);
  for (const target of targets) {
    const targetRecords = records.get(target);
    console.log(`\n=== target a=${target}: ${targetRecords.length} record improvements ===`);
    for (const candidate of targetRecords.slice(-12)) console.log(describe(candidate));
    console.log('block minima:');
    for (const candidate of blockSummaries.get(target).slice(-12)) {
      console.log(`block=${candidate.blockStart}-${candidate.blockEnd} | ${describe(candidate)}`);
    }
    const best = globalBest.get(target);
    console.log(best === null ? 'best: none' : `best: ${describe(best)}`);
  }
}

function usage() {
  console.log([
    'Usage:',
    '  node pi-modular-return.js CONVERGENTS DECIMAL_PLACES BLOCK_SIZE MIN_RATIO INDEX_STRIDE [TARGET ...]',
    '',
    'Example:',
    '  node pi-modular-return.js 2000 3000 250 0.5 10 -5',
  ].join('\n'));
}

const args = process.argv.slice(2);
try {
  if (args.length < 5) {
    usage();
    process.exitCode = 1;
  } else {
    const convergentCount = Number(args[0]);
    const decimalPlaces = Number(args[1]);
    const blockSize = Number(args[2]);
    const minimumExponentRatio = Number(args[3]);
    const indexStride = Number(args[4]);
    const targets = args.length > 5 ? args.slice(5).map(Number) : [-5];
    search(
      convergentCount,
      decimalPlaces,
      targets,
      blockSize,
      minimumExponentRatio,
      indexStride,
    );
  }
} catch (error) {
  console.error(error.stack || error.message);
  process.exitCode = 1;
}
