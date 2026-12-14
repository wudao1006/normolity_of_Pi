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

function gcd(a, b) {
  if (a < 0n) a = -a;
  if (b < 0n) b = -b;
  while (b !== 0n) [a, b] = [b, a % b];
  return a;
}

function positiveMod(value, modulus) {
  const result = value % modulus;
  return result < 0n ? result + modulus : result;
}

function decimalExponentFloor(value) {
  return value.toString().length - 1;
}

function log10BigInt(value) {
  const text = value.toString();
  const take = Math.min(15, text.length);
  return Math.log10(Number(text.slice(0, take))) + text.length - take;
}

function findDivisorHits(candidates, targets) {
  const hits = [];
  let tested = 0;
  for (const candidate of candidates) {
    const { index, denominator, partnerDenominator, label } = candidate;
    if (gcd(denominator, 10n) !== 1n) continue;
    const product = denominator * partnerDenominator;
    const maximumExponent = decimalExponentFloor(product) - 1;
    if (maximumExponent < 1) continue;
    let power = 10n % denominator;
    let powerOfTen = 10n;
    for (let exponent = 1; exponent <= maximumExponent; exponent += 1) {
      for (const target of targets) {
        const targetBigInt = BigInt(target);
        if (power !== positiveMod(targetBigInt, denominator)) continue;
        const coefficient = powerOfTen - targetBigInt;
        if (coefficient <= 0n || coefficient < denominator) continue;
        hits.push({
          index,
          label,
          denominatorDigits: denominator.toString().length,
          partnerDenominatorDigits: partnerDenominator.toString().length,
          exponent,
          target,
          logBound: log10BigInt(coefficient) - log10BigInt(product),
        });
      }
      power = (power * 10n) % denominator;
      powerOfTen *= 10n;
    }
    tested += 1;
  }
  return { hits, tested };
}

function printHits(result, targets) {
  console.log(`denominators tested: ${result.tested}`);
  console.log(`targets: ${targets.join(', ')}`);
  console.log(`divisor hits inside the useful range: ${result.hits.length}`);
  for (const hit of result.hits) {
    console.log([
      `j=${hit.index}`,
      hit.label,
      `a=${hit.target}`,
      `n=${hit.exponent}`,
      `digits(d)=${hit.denominatorDigits}`,
      `digits(partner)=${hit.partnerDenominatorDigits}`,
      `log10(error bound)<${hit.logBound.toFixed(6)}`,
    ].join(' | '));
  }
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
  return { terms, values, stableLength };
}

function search(convergentCount, decimalPlaces, targets) {
  const { values, stableLength } = buildStableData(convergentCount, decimalPlaces);
  const candidates = [];

  for (let index = 1; index + 1 < stableLength; index += 1) {
    const current = values[index];
    const next = values[index + 1];
    candidates.push({
      index,
      denominator: current.q,
      partnerDenominator: next.q,
      label: 'convergent',
    });
  }
  const result = findDivisorHits(candidates, targets);

  console.log(`stable-input decimal places: ${decimalPlaces}`);
  console.log(`continued-fraction terms requested: ${convergentCount}`);
  printHits(result, targets);
}

function searchSemiconvergents(convergentCount, decimalPlaces, targets, partialQuotientCap) {
  const { terms, values, stableLength } = buildStableData(convergentCount, decimalPlaces);
  const candidates = [];
  let properSemiconvergents = 0;
  let skipped = 0;

  // Keep convergent endpoints with their sharper q_j q_{j+1} error bound.
  for (let index = 1; index + 1 < stableLength; index += 1) {
    candidates.push({
      index,
      denominator: values[index].q,
      partnerDenominator: values[index + 1].q,
      label: 'convergent',
    });
  }

  for (let index = 1; index + 1 < stableLength; index += 1) {
    const partialQuotient = terms[index + 1];
    if (partialQuotient > BigInt(partialQuotientCap)) {
      skipped += 1;
      continue;
    }
    // r = a_{j+1} is the next convergent, already included above with a
    // stronger bound. Here retain only proper intermediate fractions.
    for (let multiplier = 1n; multiplier < partialQuotient; multiplier += 1n) {
      const denominator = multiplier * values[index].q + values[index - 1].q;
      if ((denominator * values[index].q).toString().length >= decimalPlaces - 5) break;
      candidates.push({
        index,
        denominator,
        partnerDenominator: values[index].q,
        label: `semi-r=${multiplier}`,
      });
      properSemiconvergents += 1;
    }
  }
  const result = findDivisorHits(candidates, targets);
  console.log(`stable-input decimal places: ${decimalPlaces}`);
  console.log(`continued-fraction terms requested: ${convergentCount}`);
  console.log(`convergents generated: ${Math.max(0, stableLength - 2)}`);
  console.log(`proper semiconvergents generated: ${properSemiconvergents}`);
  console.log(`partial quotients skipped above cap ${partialQuotientCap}: ${skipped}`);
  printHits(result, targets);
}

function printJsonConvergents(convergentCount, decimalPlaces) {
  const { values, stableLength } = buildStableData(convergentCount, decimalPlaces);
  console.log(JSON.stringify(values.slice(1, stableLength).map((value, offset) => ({
    index: offset + 1,
    p: value.p.toString(),
    q: value.q.toString(),
  }))));
}

function usage() {
  console.log([
    'Usage:',
    '  node pi-convergent-return.js CONVERGENTS DECIMAL_PLACES [TARGET ...]',
    '  node pi-convergent-return.js --semi CONVERGENTS DECIMAL_PLACES CAP [TARGET ...]',
    '  node pi-convergent-return.js --json CONVERGENTS DECIMAL_PLACES',
    '',
    'Example:',
    '  node pi-convergent-return.js 2000 3000 2 -2 3 -3 4 -4',
  ].join('\n'));
}

const args = process.argv.slice(2);
try {
  if (args[0] === '--semi' && args.length >= 4) {
    const convergentCount = Number(args[1]);
    const decimalPlaces = Number(args[2]);
    const cap = Number(args[3]);
    const targets = args.length > 4 ? args.slice(4).map(Number) : [2, -2, 3, -3, 4, -4, 5, -5];
    searchSemiconvergents(convergentCount, decimalPlaces, targets, cap);
  } else if (args[0] === '--json' && args.length === 3) {
    printJsonConvergents(Number(args[1]), Number(args[2]));
  } else if (args.length < 2) {
    usage();
    process.exitCode = 1;
  } else {
    const convergentCount = Number(args[0]);
    const decimalPlaces = Number(args[1]);
    const targets = args.length > 2 ? args.slice(2).map(Number) : [2, -2, 3, -3, 4, -4];
    search(convergentCount, decimalPlaces, targets);
  }
} catch (error) {
  console.error(error.stack || error.message);
  process.exitCode = 1;
}
