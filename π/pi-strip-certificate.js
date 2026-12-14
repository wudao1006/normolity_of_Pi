#!/usr/bin/env node
'use strict';

function usage() {
  console.log([
    'Usage:',
    '  node pi-strip-certificate.js WORD',
    '  node pi-strip-certificate.js --all LENGTH',
    '',
    'WORD must contain decimal digits only. --all is limited to LENGTH <= 5.',
  ].join('\n'));
}

function buildAvoidanceMatrix(word) {
  const k = word.length;
  const matrix = Array.from({ length: k }, () => Array(k).fill(0));

  for (let state = 0; state < k; state += 1) {
    const prefix = word.slice(0, state);
    for (let digit = 0; digit <= 9; digit += 1) {
      const candidate = prefix + String(digit);
      let next = Math.min(k, candidate.length);
      while (next > 0 && !candidate.endsWith(word.slice(0, next))) {
        next -= 1;
      }
      if (next < k) {
        matrix[state][next] += 1;
      }
    }
  }

  return matrix;
}

function spectralRadius(matrix) {
  const size = matrix.length;
  let vector = Array(size).fill(1 / size);
  let eigenvalue = 0;

  for (let iteration = 0; iteration < 20000; iteration += 1) {
    const next = Array(size).fill(0);
    for (let row = 0; row < size; row += 1) {
      for (let column = 0; column < size; column += 1) {
        next[column] += vector[row] * matrix[row][column];
      }
    }

    const norm = next.reduce((sum, value) => sum + value, 0);
    if (norm === 0) return 0;
    for (let i = 0; i < size; i += 1) next[i] /= norm;

    if (Math.abs(norm - eigenvalue) < 1e-14 * Math.max(1, norm)) {
      return norm;
    }
    eigenvalue = norm;
    vector = next;
  }

  return eigenvalue;
}

function certificate(word) {
  const lambda = spectralRadius(buildAvoidanceMatrix(word));
  const dimension = Math.log(lambda) / Math.log(10);
  const logCostSlope = Math.log(10) * (1 - dimension) / dimension;

  return {
    word,
    length: word.length,
    lambda,
    dimension,
    logCostSlope,
    twoExponentSlope: logCostSlope / Math.log(2),
    fiveExponentSlope: logCostSlope / Math.log(5),
  };
}

function printCertificate(result) {
  console.log(`word: ${result.word}`);
  console.log(`length: ${result.length}`);
  console.log(`avoidance spectral radius lambda_w: ${result.lambda.toFixed(12)}`);
  console.log(`avoidance entropy dimension d_w: ${result.dimension.toFixed(12)}`);
  console.log(`required logarithmic strip slope: ${result.logCostSlope.toFixed(12)}`);
  console.log(`equivalent one-sided x2 exponent slope: ${result.twoExponentSlope.toFixed(12)}`);
  console.log(`equivalent symmetric strip exponent slope: ${result.fiveExponentSlope.toFixed(12)}`);
  console.log('');
  console.log('Certificate: if this word is absent from x, then');
  console.log(`  R_x(L) >= ${result.logCostSlope.toFixed(12)} * L - O_word(1),`);
  console.log('where R_x(L) is the least logarithmic distance from the diagonal');
  console.log('needed by the x2,x5 semigroup orbit to cover every length-L decimal cylinder.');
}

function enumerateWords(length) {
  if (!Number.isInteger(length) || length < 1 || length > 5) {
    throw new Error('--all LENGTH requires an integer from 1 to 5');
  }

  const count = 10 ** length;
  let easiest = null;
  let hardest = null;
  for (let value = 0; value < count; value += 1) {
    const word = String(value).padStart(length, '0');
    const result = certificate(word);
    if (easiest === null || result.logCostSlope > easiest.logCostSlope) easiest = result;
    if (hardest === null || result.logCostSlope < hardest.logCostSlope) hardest = result;
  }

  console.log(`length: ${length}`);
  console.log(`words checked: ${count}`);
  console.log(`strongest obstruction: ${easiest.word} (slope ${easiest.logCostSlope.toFixed(12)})`);
  console.log(`weakest obstruction: ${hardest.word} (slope ${hardest.logCostSlope.toFixed(12)})`);
}

const args = process.argv.slice(2);
try {
  if (args.length === 1 && /^\d+$/.test(args[0])) {
    printCertificate(certificate(args[0]));
  } else if (args.length === 2 && args[0] === '--all') {
    enumerateWords(Number(args[1]));
  } else {
    usage();
    process.exitCode = 1;
  }
} catch (error) {
  console.error(error.message);
  process.exitCode = 1;
}
