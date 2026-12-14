#!/usr/bin/env node

// Empirical probe only: no finite prefix can prove or disprove normality.

const DIGITS_PER_TERM = 14.181647462725477;
const C3_OVER_24 = 10939058860032000n;

function binarySplit(a, b) {
  if (b - a === 1) {
    if (a === 0) {
      return { p: 1n, q: 1n, t: 13591409n };
    }

    const k = BigInt(a);
    const p = (6n * k - 5n) * (2n * k - 1n) * (6n * k - 1n);
    const q = k * k * k * C3_OVER_24;
    let t = p * (13591409n + 545140134n * k);
    if (a % 2 === 1) t = -t;
    return { p, q, t };
  }

  const m = Math.floor((a + b) / 2);
  const left = binarySplit(a, m);
  const right = binarySplit(m, b);
  return {
    p: left.p * right.p,
    q: left.q * right.q,
    t: left.t * right.q + left.p * right.t,
  };
}

function integerSqrt(n) {
  if (n < 0n) throw new RangeError("square root of a negative integer");
  if (n < 2n) return n;

  const bitLength = n.toString(2).length;
  let x = 1n << BigInt(Math.ceil(bitLength / 2));
  while (true) {
    const next = (x + n / x) >> 1n;
    if (next >= x) return x;
    x = next;
  }
}

function piDecimalDigits(digitCount) {
  const guardDigits = 25;
  const workDigits = digitCount + guardDigits;
  const terms = Math.ceil(workDigits / DIGITS_PER_TERM) + 1;
  const { q, t } = binarySplit(0, terms);
  const scale = 10n ** BigInt(workDigits);
  const sqrt = integerSqrt(10005n * scale * scale);
  const scaledPi = (q * 426880n * sqrt) / t;
  const text = scaledPi.toString();

  if (!text.startsWith("314159265358979323846264338327950288419716939937510")) {
    throw new Error("pi prefix verification failed");
  }

  return text.slice(1, digitCount + 1);
}

function blockStats(digits, width) {
  const bucketCount = 10 ** width;
  const counts = new Uint32Array(bucketCount);
  const windows = digits.length - width + 1;
  let value = 0;

  for (let i = 0; i < width; i += 1) {
    value = value * 10 + digits.charCodeAt(i) - 48;
  }
  counts[value] += 1;

  const place = 10 ** (width - 1);
  for (let i = width; i < digits.length; i += 1) {
    value = (value % place) * 10 + digits.charCodeAt(i) - 48;
    counts[value] += 1;
  }

  const expected = windows / bucketCount;
  let chiSquare = 0;
  let min = Number.POSITIVE_INFINITY;
  let max = Number.NEGATIVE_INFINITY;
  let minIndex = 0;
  let maxIndex = 0;
  let missing = 0;

  for (let i = 0; i < counts.length; i += 1) {
    const count = counts[i];
    const difference = count - expected;
    chiSquare += (difference * difference) / expected;
    if (count === 0) missing += 1;
    if (count < min) {
      min = count;
      minIndex = i;
    }
    if (count > max) {
      max = count;
      maxIndex = i;
    }
  }

  const standardDeviation = Math.sqrt(expected * (1 - 1 / bucketCount));
  const degreesOfFreedom = bucketCount - 1;
  return {
    width,
    windows,
    expected,
    missing,
    min,
    minBlock: String(minIndex).padStart(width, "0"),
    max,
    maxBlock: String(maxIndex).padStart(width, "0"),
    maxBlockZ: (max - expected) / standardDeviation,
    minBlockZ: (min - expected) / standardDeviation,
    chiSquare,
    chiSquareStandardized:
      (chiSquare - degreesOfFreedom) / Math.sqrt(2 * degreesOfFreedom),
  };
}

function longestRun(digits) {
  let bestDigit = digits[0];
  let bestLength = 1;
  let bestEnd = 0;
  let currentLength = 1;

  for (let i = 1; i < digits.length; i += 1) {
    if (digits[i] === digits[i - 1]) {
      currentLength += 1;
    } else {
      currentLength = 1;
    }
    if (currentLength > bestLength) {
      bestLength = currentLength;
      bestDigit = digits[i];
      bestEnd = i;
    }
  }

  return {
    digit: bestDigit,
    length: bestLength,
    position: bestEnd - bestLength + 2,
  };
}

function prefixDigitChecks(digits) {
  const checks = [];
  const counts = new Uint32Array(10);
  let nextPower = 1000;

  for (let i = 0; i < digits.length; i += 1) {
    counts[digits.charCodeAt(i) - 48] += 1;
    const length = i + 1;
    if (length === nextPower || length === digits.length) {
      const expected = length / 10;
      const sd = Math.sqrt(length * 0.1 * 0.9);
      let maxAbsZ = 0;
      let digit = 0;
      let signedZ = 0;
      for (let d = 0; d < 10; d += 1) {
        const z = (counts[d] - expected) / sd;
        if (Math.abs(z) > maxAbsZ) {
          maxAbsZ = Math.abs(z);
          digit = d;
          signedZ = z;
        }
      }
      checks.push({ length, digit, count: counts[digit], z: signedZ });
      nextPower *= 10;
    }
  }
  return checks;
}

function adjacentChecks(digits) {
  let equal = 0;
  let sumX = 0;
  let sumY = 0;
  let sumXX = 0;
  let sumYY = 0;
  let sumXY = 0;
  const pairs = digits.length - 1;

  for (let i = 0; i < pairs; i += 1) {
    const x = digits.charCodeAt(i) - 48;
    const y = digits.charCodeAt(i + 1) - 48;
    if (x === y) equal += 1;
    sumX += x;
    sumY += y;
    sumXX += x * x;
    sumYY += y * y;
    sumXY += x * y;
  }

  const numerator = pairs * sumXY - sumX * sumY;
  const denominator = Math.sqrt(
    (pairs * sumXX - sumX * sumX) * (pairs * sumYY - sumY * sumY),
  );
  const expectedEqual = pairs * 0.1;
  return {
    pairs,
    equal,
    equalZ: (equal - expectedEqual) / Math.sqrt(pairs * 0.1 * 0.9),
    correlation: numerator / denominator,
  };
}

function returnToTwicePiCheck(digits) {
  const targetLength = Math.min(100, digits.length - 2);
  const guardedDigits = digits.slice(0, targetLength + 1);
  const scale = 10n ** BigInt(guardedDigits.length);
  const scaledPi = BigInt(`3${guardedDigits}`);
  const target = ((2n * scaledPi) % scale)
    .toString()
    .padStart(guardedDigits.length, "0")
    .slice(0, targetLength);

  let matchedDigits = 0;
  let position = -1;
  for (let width = 1; width <= target.length; width += 1) {
    const found = digits.indexOf(target.slice(0, width));
    if (found === -1) break;
    matchedDigits = width;
    position = found + 1;
  }

  const pattern = target.slice(0, matchedDigits);
  let occurrences = 0;
  let from = 0;
  while (pattern.length > 0) {
    const found = digits.indexOf(pattern, from);
    if (found === -1) break;
    occurrences += 1;
    from = found + 1;
  }

  return { target, matchedDigits, pattern, position, occurrences };
}

function formatNumber(value, digits = 3) {
  return Number(value).toLocaleString("en-US", {
    maximumFractionDigits: digits,
    minimumFractionDigits: digits,
  });
}

function main() {
  const digitCount = Number.parseInt(process.argv[2] || "1000000", 10);
  if (!Number.isSafeInteger(digitCount) || digitCount < 1000) {
    throw new Error("digit count must be an integer of at least 1000");
  }

  const started = Date.now();
  process.stderr.write(`Generating ${digitCount.toLocaleString()} digits of pi...\n`);
  const digits = piDecimalDigits(digitCount);
  const generated = Date.now();

  console.log(`Digits tested: ${digitCount.toLocaleString()}`);
  console.log(`Generation time: ${formatNumber((generated - started) / 1000)} s`);
  console.log(`Verified prefix: 3.${digits.slice(0, 60)}...`);
  console.log("\nBlock frequencies (overlapping windows):");
  console.log("k  expected   missing  min block=count (z)     max block=count (z)     chi-z");
  for (let width = 1; width <= 6; width += 1) {
    const stats = blockStats(digits, width);
    console.log(
      `${width}  ${formatNumber(stats.expected, 3).padStart(10)}  ` +
        `${String(stats.missing).padStart(7)}  ` +
        `${stats.minBlock}=${stats.min} (${formatNumber(stats.minBlockZ, 2)})`.padEnd(23) +
        `${stats.maxBlock}=${stats.max} (${formatNumber(stats.maxBlockZ, 2)})`.padEnd(24) +
        `${formatNumber(stats.chiSquareStandardized, 2)}`,
    );
  }

  console.log("\nLargest one-digit deviation at selected prefix lengths:");
  for (const check of prefixDigitChecks(digits)) {
    console.log(
      `N=${check.length.toLocaleString().padStart(9)}: digit ${check.digit}, ` +
        `count=${check.count.toLocaleString()}, z=${formatNumber(check.z, 3)}`,
    );
  }

  const run = longestRun(digits);
  const adjacent = adjacentChecks(digits);
  const twicePiReturn = returnToTwicePiCheck(digits);
  console.log(
    `\nLongest identical-digit run: ${run.digit.repeat(run.length)} ` +
      `(length ${run.length}, starts at decimal position ${run.position.toLocaleString()})`,
  );
  console.log(
    `Equal adjacent pairs: ${adjacent.equal.toLocaleString()} / ` +
      `${adjacent.pairs.toLocaleString()} (z=${formatNumber(adjacent.equalZ, 3)})`,
  );
  console.log(`Lag-1 digit correlation: ${formatNumber(adjacent.correlation, 6)}`);
  console.log(
    `Longest prefix match to fractional 2*pi: ${twicePiReturn.pattern} ` +
      `(${twicePiReturn.matchedDigits} digits, starts at decimal position ` +
      `${twicePiReturn.position.toLocaleString()}, ` +
      `${twicePiReturn.occurrences.toLocaleString()} occurrence(s))`,
  );
  console.log(
    `This gives ||(10^${twicePiReturn.position - 1} - 2)pi|| ` +
      `< 10^-${twicePiReturn.matchedDigits}.`,
  );
  console.log(`Analysis time: ${formatNumber((Date.now() - generated) / 1000)} s`);
  console.log("\nInterpretation: these are finite-sample diagnostics, not a normality proof.");
}

if (require.main === module) main();
module.exports = { binarySplit, integerSqrt, piDecimalDigits };
