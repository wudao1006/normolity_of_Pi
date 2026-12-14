'use strict';

function gcd(a, b) {
  if (a < 0n) a = -a;
  if (b < 0n) b = -b;
  while (b !== 0n) [a, b] = [b, a % b];
  return a;
}

function coefficients(count) {
  let numerator = 1n;
  let denominator = 1n;
  let powerOfTen = 1n;
  const result = [];

  for (let m = 1; m <= count; m += 1) {
    powerOfTen *= 10n;
    let coefficient = 0;

    // tan(theta - atan(10^-m)) = (r - 10^-m)/(1 + r*10^-m).
    while (numerator * powerOfTen >= denominator) {
      const nextNumerator = numerator * powerOfTen - denominator;
      const nextDenominator = denominator * powerOfTen + numerator;
      const divisor = gcd(nextNumerator, nextDenominator);

      numerator = nextNumerator / divisor;
      denominator = nextDenominator / divisor;
      coefficient += 1;
    }

    if (coefficient > 9) {
      throw new Error(`Coefficient bound failed at m=${m}: ${coefficient}`);
    }
    result.push(coefficient);
  }

  return { result, numerator, denominator };
}

const count = Number.parseInt(process.argv[2] || '35', 10);
if (!Number.isSafeInteger(count) || count < 1) {
  throw new Error('Usage: node pi-decimal-machin.js [positive coefficient count]');
}

const { result, numerator, denominator } = coefficients(count);
const digitString = result.join('');
let angle = 0;

for (let m = 1; m <= Math.min(count, 300); m += 1) {
  angle += result[m - 1] * Math.atan(10 ** -m);
}

console.log(`coefficients (${count}): ${digitString}`);
console.log(`max coefficient: ${Math.max(...result)}`);
console.log(`4 * partial sum: ${(4 * angle).toPrecision(17)}`);
console.log(`Math.PI:         ${Math.PI.toPrecision(17)}`);
console.log(
  `residual rational size: ${numerator.toString().length}/${denominator.toString().length} decimal digits`,
);
