#!/usr/bin/env node
'use strict';

// Audits the coefficient and denominator structure of
//   pi = sum_{n>=1} c_n / (n * 10^n),
// where c_1=28, c_2=72, c_3=-40 and
// c_n=8c_{n-1}-32c_{n-2}+80c_{n-3}-100c_{n-4}.

function abs(x) {
  return x < 0n ? -x : x;
}

function gcd(a, b) {
  a = abs(a);
  b = abs(b);
  while (b !== 0n) {
    const r = a % b;
    a = b;
    b = r;
  }
  return a;
}

function lcm(a, b) {
  return (a / gcd(a, b)) * b;
}

function mod(a, m) {
  const r = a % m;
  return r < 0n ? r + m : r;
}

function inverseMod(a, modulus) {
  let oldR = mod(a, modulus);
  let r = modulus;
  let oldS = 1n;
  let s = 0n;
  while (r !== 0n) {
    const quotient = oldR / r;
    [oldR, r] = [r, oldR - quotient * r];
    [oldS, s] = [s, oldS - quotient * s];
  }
  if (oldR !== 1n) throw new Error('modular inverse does not exist');
  return mod(oldS, modulus);
}

function primesUpTo(limit) {
  const composite = new Uint8Array(limit + 1);
  const primes = [];
  for (let p = 2; p <= limit; p += 1) {
    if (composite[p]) continue;
    primes.push(p);
    if (p * p <= limit) {
      for (let q = p * p; q <= limit; q += p) composite[q] = 1;
    }
  }
  return primes;
}

function oddPrimeFactorization(value) {
  let n = value;
  while (n % 2 === 0) n /= 2;
  const factors = [];
  for (let p = 3; p * p <= n; p += 2) {
    if (n % p !== 0) continue;
    let exponent = 0;
    while (n % p === 0) {
      n /= p;
      exponent += 1;
    }
    factors.push([p, exponent]);
  }
  if (n > 1) factors.push([n, 1]);
  return factors;
}

function oddDivisors(value) {
  let divisors = [1];
  for (const [p, exponent] of oddPrimeFactorization(value)) {
    const previous = divisors.slice();
    let power = 1;
    for (let k = 1; k <= exponent; k += 1) {
      power *= p;
      for (const divisor of previous) divisors.push(divisor * power);
    }
  }
  return divisors;
}

function mobiusCharacterDivisors(value) {
  let weighted = [[1, 1]];
  for (const [p] of oddPrimeFactorization(value)) {
    const character = p % 4 === 1 ? 1 : -1;
    const previous = weighted.slice();
    for (const [divisor, weight] of previous) {
      weighted.push([divisor * p, -weight * character]);
    }
  }
  return weighted;
}

function coefficients(limit) {
  const c = Array(limit + 1).fill(0n);
  if (limit >= 1) c[1] = 28n;
  if (limit >= 2) c[2] = 72n;
  if (limit >= 3) c[3] = -40n;
  for (let n = 4; n <= limit; n += 1) {
    c[n] = 8n * c[n - 1] - 32n * c[n - 2]
      + 80n * c[n - 3] - 100n * c[n - 4];
  }
  return c;
}

function reducedPartialSumDenominator(c, terms) {
  let common = 1n;
  for (let n = 1; n <= terms; n += 1) common = lcm(common, BigInt(n));

  const powers10 = Array(terms + 1).fill(1n);
  for (let n = 1; n <= terms; n += 1) powers10[n] = 10n * powers10[n - 1];

  let numerator = 0n;
  for (let n = 1; n <= terms; n += 1) {
    numerator += c[n] * powers10[terms - n] * (common / BigInt(n));
  }
  const denominator = powers10[terms] * common;
  const divisor = gcd(numerator, denominator);
  return {
    numerator: numerator / divisor,
    denominator: denominator / divisor,
  };
}

function main() {
  const coefficientLimit = Number(process.argv[2] || 1000);
  const denominatorTerms = Number(process.argv[3] || Math.min(300, coefficientLimit));
  if (!Number.isSafeInteger(coefficientLimit) || coefficientLimit < 3) {
    throw new Error('coefficient limit must be an integer at least 3');
  }
  if (!Number.isSafeInteger(denominatorTerms)
      || denominatorTerms < 1
      || denominatorTerms > coefficientLimit) {
    throw new Error('denominator term count must lie between 1 and the coefficient limit');
  }

  const c = coefficients(coefficientLimit);
  const primes = primesUpTo(coefficientLimit);
  const failures = [];
  for (const p of primes) {
    if (p === 2) continue;
    const modulus = BigInt(p);
    const character = p % 4 === 1 ? 1n : -1n;
    const expected = mod(28n * character, modulus);
    const actual = mod(c[p], modulus);
    if (actual !== expected) failures.push({p, actual, expected});
  }


  const machin = Array(coefficientLimit + 1).fill(0n);
  const integralityFailures = [];
  const divisibilityByFourFailures = [];
  for (let n = 1; n <= coefficientLimit; n += 1) {
    let numerator = 0n;
    for (const [divisor, weight] of mobiusCharacterDivisors(n)) {
      numerator += BigInt(weight) * c[n / divisor];
    }
    if (numerator % BigInt(n) !== 0n) integralityFailures.push(n);
    machin[n] = numerator / BigInt(n);
    if (machin[n] % 4n !== 0n) divisibilityByFourFailures.push(n);
  }

  const inversionFailures = [];
  for (let n = 1; n <= coefficientLimit; n += 1) {
    let reconstructed = 0n;
    for (const quotient of oddDivisors(n)) {
      const character = quotient % 4 === 1 ? 1n : -1n;
      const divisor = n / quotient;
      reconstructed += BigInt(divisor) * machin[divisor] * character;
    }
    if (reconstructed !== c[n]) inversionFailures.push(n);
  }
  const coefficientZeros = [];
  const signMismatches = [];
  const parityCriterionFailures = [];
  const modFiveCriterionFailures = [];
  const modTwentyFiveFormulaFailures = [];
  const lastDigitCounts = Array(10).fill(0);
  let divisibleByTwentyFive = 0;
  const deepFiveAdicAudits = Array.from({length: 6}, (_, index) => ({
    s: index + 1,
    qualified: 0,
    failures: 0,
  }));
  const decimalZeroAudits = Array.from({length: 6}, (_, index) => {
    const s = index + 1;
    let minimumPowerOfTwo = 1;
    while ((2 ** (minimumPowerOfTwo - 1)) - minimumPowerOfTwo < s) {
      minimumPowerOfTwo += 1;
    }
    return {s, minimumPowerOfTwo, qualified: 0, failures: 0};
  });
  let refinedMod125Qualified = 0;
  let refinedMod125Failures = 0;
  for (let n = 1; n <= coefficientLimit; n += 1) {
    if (c[n] === 0n) coefficientZeros.push(n);
    if ((machin[n] > 0n) !== (c[n] > 0n)) signMismatches.push(n);

    let powerOfTwo = 0;
    let oddPart = n;
    while (oddPart % 2 === 0) {
      oddPart /= 2;
      powerOfTwo += 1;
    }
    const oddFactors = oddPrimeFactorization(oddPart);
    const oddPartIsSquarefree = oddFactors.every(([, exponent]) => exponent === 1);
    const expectedOdd = powerOfTwo <= 1 && oddPartIsSquarefree;
    const piOverFourCoefficient = machin[n] / 4n;
    const actualOdd = mod(piOverFourCoefficient, 2n) === 1n;
    if (actualOdd !== expectedOdd) parityCriterionFailures.push(n);

    if (n > 1 && n % 5 !== 0) {
      const hasOneModFourPrime = oddFactors.some(([p]) => p % 4 === 1);
      const actualDivisibleByFive = mod(piOverFourCoefficient, 5n) === 0n;
      if (actualDivisibleByFive !== hasOneModFourPrime) {
        modFiveCriterionFailures.push(n);
      }
    }
    if (mod(piOverFourCoefficient, 25n) === 0n) divisibleByTwentyFive += 1;
    if (n % 5 !== 0) {
      let productS = 1n;
      let productR = 1n;
      let productU = 1n;
      const characterOfOddPart = oddPart % 4 === 1 ? 1n : -1n;
      for (const [p] of oddFactors) {
        const character = p % 4 === 1 ? 1n : -1n;
        const inverse = inverseMod(BigInt(p), 25n);
        productS = mod(productS * (1n - character), 25n);
        productR = mod(productR * (1n - character * inverse), 25n);
        productU = mod(productU * (1n - inverse), 25n);
      }
      let expectedG;
      if (powerOfTwo === 0) {
        expectedG = 14n * productS
          + 5n * BigInt(oddPart) * productR
          + 5n * BigInt(oddPart) * characterOfOddPart * productU;
        if (oddPart === 1) expectedG += 4n * characterOfOddPart;
      } else if (powerOfTwo === 1) {
        expectedG = 17n * productS + 5n * BigInt(oddPart) * productR;
      } else {
        const power = 2n ** BigInt(powerOfTwo - 2);
        expectedG = 11n * productS
          + 5n * power * BigInt(oddPart) * productR;
      }
      const actualG = BigInt(n) * machin[n];
      if (mod(expectedG, 25n) !== mod(actualG, 25n)) {
        modTwentyFiveFormulaFailures.push(n);
      }
    }
    if (n % 5 !== 0) {
      for (const audit of deepFiveAdicAudits) {
        const period = 4 * (5 ** (audit.s - 1));
        const minimumPowerOfTwo = Math.ceil(Math.log2(audit.s));
        const hasPeriodOnePrime = oddFactors.some(([p]) => p % period === 1);
        if (powerOfTwo >= minimumPowerOfTwo && hasPeriodOnePrime) {
          audit.qualified += 1;
          if (mod(piOverFourCoefficient, 5n ** BigInt(audit.s)) !== 0n) {
            audit.failures += 1;
          }
        }
      }
      for (const audit of decimalZeroAudits) {
        const period = 4 * (5 ** (audit.s - 1));
        const hasPeriodOnePrime = oddFactors.some(([p]) => p % period === 1);
        if (powerOfTwo >= audit.minimumPowerOfTwo && hasPeriodOnePrime) {
          audit.qualified += 1;
          if (mod(piOverFourCoefficient, 10n ** BigInt(audit.s)) !== 0n) {
            audit.failures += 1;
          }
        }
      }
      const hasOneModHundredPrime = oddFactors.some(([p]) => p % 100 === 1);
      if (hasOneModHundredPrime && (powerOfTwo >= 2 || !oddPartIsSquarefree)) {
        refinedMod125Qualified += 1;
        if (mod(piOverFourCoefficient, 125n) !== 0n) refinedMod125Failures += 1;
      }
    }
    lastDigitCounts[Number(mod(piOverFourCoefficient, 10n))] += 1;
  }

  const reduced = reducedPartialSumDenominator(c, denominatorTerms);
  const topPrimes = primes.filter((p) => p > denominatorTerms / 2 && p <= denominatorTerms);
  const certifiedTopPrimes = topPrimes.filter((p) => p !== 7);
  const missingTopPrimes = certifiedTopPrimes.filter(
    (p) => reduced.denominator % BigInt(p) !== 0n,
  );
  let certifiedProduct = 1n;
  for (const p of certifiedTopPrimes) certifiedProduct *= BigInt(p);

  console.log(`checked odd primes through ${coefficientLimit}`);
  console.log(`Frobenius congruence failures: ${failures.length}`);
  if (failures.length) console.log(failures.slice(0, 10));
  console.log(`integral Machin-transform failures: ${integralityFailures.length}`);
  console.log(`Machin coefficients not divisible by 4: ${divisibilityByFourFailures.length}`);
  console.log(`Machin inversion failures: ${inversionFailures.length}`);
  console.log(`zero logarithmic coefficients: ${coefficientZeros.length}`);
  console.log(`Machin/logarithmic sign mismatches: ${signMismatches.length}`);
  console.log(`parity-criterion failures: ${parityCriterionFailures.length}`);
  console.log(`mod-5 criterion failures away from multiples of 5: ${modFiveCriterionFailures.length}`);
  console.log(`mod-25 formula failures away from multiples of 5: ${modTwentyFiveFormulaFailures.length}`);
  console.log(`pi/4 coefficients divisible by 25: ${divisibleByTwentyFive}`);
  console.log(`deep 5-adic audits: ${JSON.stringify(deepFiveAdicAudits)}`);
  console.log(`decimal-zero audits: ${JSON.stringify(decimalZeroAudits)}`);
  console.log(`refined mod-125 audit: ${refinedMod125Qualified} qualified, ${refinedMod125Failures} failures`);
  console.log(`pi/4 coefficient last-digit counts: ${lastDigitCounts.join(', ')}`);
  console.log(`first Machin coefficients: ${machin.slice(1, 13).join(', ')}`);
  console.log(`first pi/4 coefficients: ${machin.slice(1, 13).map((x) => x / 4n).join(', ')}`);
  console.log(`partial sum terms: ${denominatorTerms}`);
  console.log(`reduced denominator decimal digits: ${reduced.denominator.toString().length}`);
  console.log(`primes in (${denominatorTerms / 2}, ${denominatorTerms}]: ${topPrimes.length}`);
  console.log(`missing top-half prime factors: ${missingTopPrimes.length}`);
  if (missingTopPrimes.length) console.log(missingTopPrimes);
  console.log(`certified prime-product decimal digits: ${certifiedProduct.toString().length}`);
}

main();
