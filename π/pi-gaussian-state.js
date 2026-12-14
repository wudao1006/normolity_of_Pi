'use strict';

function gcd(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b !== 0n) [a, b] = [b, a % b];
  return a;
}

function modPow(base, exponent, modulus) {
  let result = 1n;
  base %= modulus;
  while (exponent > 0n) {
    if (exponent & 1n) result = (result * base) % modulus;
    base = (base * base) % modulus;
    exponent >>= 1n;
  }
  return result;
}

function factorSmall(n, limit = 1_000_000n) {
  const factors = [];
  for (let p = 2n; p * p <= n && p <= limit; p += p === 2n ? 1n : 2n) {
    if (n % p !== 0n) continue;
    let exponent = 0;
    while (n % p === 0n) {
      n /= p;
      exponent += 1;
    }
    factors.push([p, exponent]);
  }
  return { factors, remainder: n };
}

function multiplicativeOrder10(modulus, factorsOfPhi) {
  let phi = modulus - 1n;
  let order = phi;
  for (const [prime] of factorsOfPhi) {
    while (order % prime === 0n && modPow(10n, order / prime, modulus) === 1n) {
      order /= prime;
    }
  }
  return order;
}

function coefficients(count) {
  let numerator = 1n;
  let denominator = 1n;
  let powerOfTen = 1n;
  const result = [];

  for (let m = 1; m <= count; m += 1) {
    powerOfTen *= 10n;
    let coefficient = 0;
    while (numerator * powerOfTen >= denominator) {
      const nextNumerator = numerator * powerOfTen - denominator;
      const nextDenominator = denominator * powerOfTen + numerator;
      const divisor = gcd(nextNumerator, nextDenominator);
      numerator = nextNumerator / divisor;
      denominator = nextDenominator / divisor;
      coefficient += 1;
    }
    result.push(coefficient);
  }
  return result;
}

const count = Number.parseInt(process.argv[2] || '35', 10);
const digits = coefficients(count);
let real = 1n;
let imaginary = 1n;
let powerOfTen = 1n;

for (let m = 1; m <= count; m += 1) {
  powerOfTen *= 10n;
  for (let repeat = 0; repeat < digits[m - 1]; repeat += 1) {
    [real, imaginary] = [real * powerOfTen + imaginary, imaginary * powerOfTen - real];
  }

  const common = gcd(real, imaginary);
  const reducedDenominator = real / common;
  const commonFactors = factorSmall(common);
  const denominatorFactors = factorSmall(reducedDenominator);
  const primeOrderData = [];

  for (const [prime] of denominatorFactors.factors) {
    if (prime > 5n) {
      const phiFactors = factorSmall(prime - 1n);
      if (phiFactors.remainder === 1n) {
        primeOrderData.push(`${prime}:${multiplicativeOrder10(prime, phiFactors.factors)}`);
      }
    }
  }

  console.log([
    m,
    digits[m - 1],
    common.toString(),
    commonFactors.factors.map(([p, e]) => `${p}^${e}`).join('*') || '1',
    reducedDenominator.toString().length,
    denominatorFactors.factors.map(([p, e]) => `${p}^${e}`).join('*') || '1',
    denominatorFactors.remainder.toString(),
    primeOrderData.join(','),
  ].join('\t'));
}
