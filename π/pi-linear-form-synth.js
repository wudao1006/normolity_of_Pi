#!/usr/bin/env node
'use strict';

function abs(value) {
  return value < 0n ? -value : value;
}

function gcd(a, b) {
  a = abs(a);
  b = abs(b);
  while (b !== 0n) {
    const next = a % b;
    a = b;
    b = next;
  }
  return a;
}

function extendedGcd(a, b) {
  const signA = a < 0n ? -1n : 1n;
  const signB = b < 0n ? -1n : 1n;
  let oldR = abs(a);
  let r = abs(b);
  let oldS = 1n;
  let s = 0n;
  let oldT = 0n;
  let t = 1n;

  while (r !== 0n) {
    const quotient = oldR / r;
    [oldR, r] = [r, oldR - quotient * r];
    [oldS, s] = [s, oldS - quotient * s];
    [oldT, t] = [t, oldT - quotient * t];
  }

  return { gcd: oldR, x: oldS * signA, y: oldT * signB };
}

class Rational {
  constructor(numerator, denominator = 1n) {
    if (denominator === 0n) throw new Error('zero denominator');
    if (denominator < 0n) {
      numerator = -numerator;
      denominator = -denominator;
    }
    const common = gcd(numerator, denominator);
    this.numerator = numerator / common;
    this.denominator = denominator / common;
  }

  add(other) {
    return new Rational(
      this.numerator * other.denominator + other.numerator * this.denominator,
      this.denominator * other.denominator,
    );
  }

  multiplyInteger(value) {
    return new Rational(this.numerator * value, this.denominator);
  }

  divideInteger(value) {
    return new Rational(this.numerator, this.denominator * value);
  }
}

function evaluatePolynomial(coefficients, n) {
  let value = 0n;
  for (const coefficient of coefficients) value = value * n + coefficient;
  return value;
}

const P0 = [
  60867901643065920n, 1402311025222353792n, 14470723426942041168n,
  88063190071996560720n, 349936747144283090428n, 948558058323541387488n,
  1775910450337084423423n, 2267102173453550031081n,
  1888167286839295642309n, 926219087924595329151n, 203162908348831933656n,
];

const P1 = [
  281201427556341093434880n, 7322090504896867559228928n,
  87209831457597091015623552n, 629049661611019429946258496n,
  3066017551085139101315515040n, 10667054261779260766882889376n,
  27274872903904098452693111000n, 51973074104501208047402674196n,
  74012716893560451515633769104n, 78199285791627472057084570886n,
  60180273781064951742729517935n, 32610873164161232620698772253n,
  11722242036123894963902865396n, 2492713092388358114498630880n,
  235757247529875283004663808n,
];

const P2 = [
  1808026060746077792794776775680n, 59734643466614275427914449543168n,
  923568741816213162733177441676544n, 8875780866018363938849235850717440n,
  59390274225322200281022686012242560n,
  293694785522776558009548044260616448n,
  1111840405134721987490664006716858912n,
  3292856121031828128212380672718441248n,
  7729456635439513427032192850349082460n,
  14477929153168505016088675653760022208n,
  21673847317267166448876296503356616449n,
  25847657558552536448884848497546441949n,
  24349214613589153208449822405468841905n,
  17852197826047775298808554253368388703n,
  9949489121137459919248608014050611730n,
  4061016510751343038717843113897589788n,
  1141134289722614824335076469108319720n,
  196610384848069665712806514029351648n,
  15599824063034945611316134148893440n,
];

const P3 = [
  60867901643065920n, 793632008791694592n, 4588979773878823440n,
  15476451367297057488n, 33662805821050442764n, 49256533024980280584n,
  49001423416714364371n, 32647130987599531629n, 13903215538367178616n,
  3407705309334959580n, 364163199174534672n,
];

function recurrenceCoefficients(index) {
  const n = BigInt(index);
  const c0 = -524288n
    * (4n * n + 11n) * (4n * n + 7n) * (4n * n + 3n)
    * (2n * n + 3n) * (1n + 2n * n) * (4n * n + 9n)
    * (4n * n + 5n) * (4n * n + 1n) * (n + 2n) * (n + 1n)
    * evaluatePolynomial(P0, n);
  const c1 = 8192n
    * (4n * n + 9n) * (4n * n + 5n) * (2n * n + 3n)
    * (4n * n + 11n) * (4n * n + 7n) * (n + 2n)
    * evaluatePolynomial(P1, n);
  const c2 = -24n * (4n * n + 9n) * (4n * n + 11n)
    * evaluatePolynomial(P2, n);
  const c3 = 9n
    * (8n * n + 23n) * (6n * n + 17n) * (3n * n + 8n)
    * (8n * n + 21n) * (2n * n + 5n) * (8n * n + 19n)
    * (3n * n + 7n) * (6n * n + 13n) * (8n * n + 17n)
    * (n + 3n) * evaluatePolynomial(P3, n);
  return [c0, c1, c2, c3];
}

function nextTerm(sequence, index) {
  const [c0, c1, c2, c3] = recurrenceCoefficients(index);
  const sum = sequence[index].multiplyInteger(c0)
    .add(sequence[index + 1].multiplyInteger(c1))
    .add(sequence[index + 2].multiplyInteger(c2));
  return sum.multiplyInteger(-1n).divideInteger(c3);
}

function lcmUpTo(limit) {
  let value = 1n;
  for (let current = 2n; current <= BigInt(limit); current += 1n) {
    value = (value / gcd(value, current)) * current;
  }
  return value;
}

function integerForms(count) {
  const constants = [
    new Rational(0n),
    new Rational(6156093056n, 525n),
    new Rational(11635755330873327616n, 2925n),
  ];
  const piCoefficients = [
    new Rational(-1n, 20n),
    new Rational(-18662336n, 5n),
    new Rational(-6331240948773888n, 5n),
  ];

  for (let index = 0; index + 3 < count; index += 1) {
    constants.push(nextTerm(constants, index));
    piCoefficients.push(nextTerm(piCoefficients, index));
  }

  const forms = [];
  for (let index = 1; index < count; index += 1) {
    const scaleNumerator = lcmUpTo(8 * index);
    const scaleDenominator = 32n ** BigInt(index);
    const scaledA = new Rational(
      constants[index].numerator * scaleNumerator,
      constants[index].denominator * scaleDenominator,
    );
    const scaledB = new Rational(
      piCoefficients[index].numerator * scaleNumerator,
      piCoefficients[index].denominator * scaleDenominator,
    );
    const clearingFactor = (scaledA.denominator / gcd(scaledA.denominator, scaledB.denominator))
      * scaledB.denominator;
    const integerA = scaledA.numerator * (clearingFactor / scaledA.denominator);
    const integerB = scaledB.numerator * (clearingFactor / scaledB.denominator);
    const common = gcd(integerA, integerB);
    forms.push({
      index,
      clearingFactor,
      rawA: integerA,
      rawB: integerB,
      gcd: common,
      A: integerA / common,
      B: integerB / common,
      errorScaleLog: logAbsBigInt(clearingFactor) - logAbsBigInt(common),
    });
  }
  return forms;
}

function logAbsBigInt(value) {
  const text = abs(value).toString();
  if (text === '0') return Number.NEGATIVE_INFINITY;
  const take = Math.min(15, text.length);
  const leading = Number(text.slice(0, take));
  return Math.log(leading) + (text.length - take) * Math.log(10);
}

function approximateRatio(numerator, denominator) {
  if (numerator === 0n) return 0;
  const sign = (numerator < 0n) === (denominator < 0n) ? 1 : -1;
  const numeratorText = abs(numerator).toString();
  const denominatorText = abs(denominator).toString();
  const take = 15;
  const numeratorLead = Number(numeratorText.slice(0, take));
  const denominatorLead = Number(denominatorText.slice(0, take));
  return sign * (numeratorLead / denominatorLead)
    * 10 ** (numeratorText.length - denominatorText.length);
}

function floorDiv(a, b) {
  let quotient = a / b;
  const remainder = a % b;
  if (remainder !== 0n && ((remainder > 0n) !== (b > 0n))) quotient -= 1n;
  return quotient;
}

function positiveMod(value, modulus) {
  const result = value % modulus;
  return result < 0n ? result + modulus : result;
}

function candidateParameters(u0, v0, stepU, stepV) {
  const candidates = new Set(['0']);
  for (const [value, step] of [[-u0, stepU], [-v0, stepV]]) {
    if (step === 0n) continue;
    const center = floorDiv(value, step);
    for (let offset = -2n; offset <= 2n; offset += 1n) {
      candidates.add((center + offset).toString());
    }
  }
  return [...candidates].map(BigInt);
}

function bestPairRepresentation(left, right, target, eta) {
  const commonB = gcd(left.B, right.B);
  const reducedLeftB = left.B / commonB;
  const reducedRightB = right.B / commonB;
  const bezout = extendedGcd(reducedLeftB, reducedRightB);
  const initialU = bezout.x * target;
  const initialV = bezout.y * target;
  const congruenceCoefficient = left.A * reducedRightB - right.A * reducedLeftB;
  const congruenceTarget = -(left.A * initialU + right.A * initialV);
  const congruenceGcd = gcd(congruenceCoefficient, commonB);
  if (congruenceTarget % congruenceGcd !== 0n) return null;

  const reducedModulus = commonB / congruenceGcd;
  let parameterBase = 0n;
  if (reducedModulus !== 1n) {
    const reducedCoefficient = congruenceCoefficient / congruenceGcd;
    const reducedTarget = congruenceTarget / congruenceGcd;
    const inverse = extendedGcd(reducedCoefficient, reducedModulus).x;
    parameterBase = positiveMod(reducedTarget * inverse, reducedModulus);
  }

  const u0 = initialU + parameterBase * reducedRightB;
  const v0 = initialV - parameterBase * reducedLeftB;
  const stepU = reducedModulus * reducedRightB;
  const stepV = -reducedModulus * reducedLeftB;
  let best = null;

  for (const parameter of candidateParameters(u0, v0, stepU, stepV)) {
    const u = u0 + parameter * stepU;
    const v = v0 + parameter * stepV;
    const leftLog = u === 0n
      ? Number.NEGATIVE_INFINITY
      : logAbsBigInt(u) + left.index * Math.log(eta) + left.errorScaleLog;
    const rightLog = v === 0n
      ? Number.NEGATIVE_INFINITY
      : logAbsBigInt(v) + right.index * Math.log(eta) + right.errorScaleLog;
    const boundLog = Math.max(leftLog, rightLog)
      + Math.log(1 + Math.exp(-Math.abs(leftLog - rightLog)))
      - logAbsBigInt(commonB);
    if (best === null || boundLog < best.boundLog) {
      best = { u, v, divisor: commonB, boundLog };
    }
  }
  return best;
}

function bestIntegerPairRepresentation(left, right, target, eta) {
  const bezout = extendedGcd(left.B, right.B);
  if (target % bezout.gcd !== 0n) return null;
  const multiplier = target / bezout.gcd;
  const u0 = bezout.x * multiplier;
  const v0 = bezout.y * multiplier;
  const stepU = right.B / bezout.gcd;
  const stepV = -left.B / bezout.gcd;
  let best = null;

  for (const parameter of candidateParameters(u0, v0, stepU, stepV)) {
    const u = u0 + parameter * stepU;
    const v = v0 + parameter * stepV;
    const leftLog = u === 0n
      ? Number.NEGATIVE_INFINITY
      : logAbsBigInt(u) + left.index * Math.log(eta) + left.errorScaleLog;
    const rightLog = v === 0n
      ? Number.NEGATIVE_INFINITY
      : logAbsBigInt(v) + right.index * Math.log(eta) + right.errorScaleLog;
    const boundLog = Math.max(leftLog, rightLog)
      + Math.log(1 + Math.exp(-Math.abs(leftLog - rightLog)));
    if (best === null || boundLog < best.boundLog) best = { u, v, boundLog };
  }
  return best;
}

function logSumExp(values) {
  const finite = values.filter(Number.isFinite);
  if (finite.length === 0) return Number.NEGATIVE_INFINITY;
  const maximum = Math.max(...finite);
  return maximum + Math.log(finite.reduce((sum, value) => sum + Math.exp(value - maximum), 0));
}

function coefficientBoundLog(coefficients, forms, eta) {
  return logSumExp(coefficients.map((coefficient, index) => (
    coefficient === 0n
      ? Number.NEGATIVE_INFINITY
      : logAbsBigInt(coefficient)
        + forms[index].index * Math.log(eta)
        + forms[index].errorScaleLog
  )));
}

function nearbyIntegers(numerator, denominator) {
  const center = floorDiv(numerator, denominator);
  const values = [];
  for (let offset = -3n; offset <= 3n; offset += 1n) values.push(center + offset);
  return values;
}

function bestTripleRepresentation(forms, target, eta) {
  const [first, second, third] = forms;
  const firstPair = extendedGcd(first.B, second.B);
  const all = extendedGcd(firstPair.gcd, third.B);
  if (target % all.gcd !== 0n) return null;

  const multiplier = target / all.gcd;
  const pairMultiplier = all.x * multiplier;
  const particular = [
    firstPair.x * pairMultiplier,
    firstPair.y * pairMultiplier,
    all.y * multiplier,
  ];
  const basisOne = [
    second.B / firstPair.gcd,
    -first.B / firstPair.gcd,
    0n,
  ];
  const basisTwo = [
    firstPair.x * (third.B / all.gcd),
    firstPair.y * (third.B / all.gcd),
    -firstPair.gcd / all.gcd,
  ];

  const candidates = new Map();
  function addCandidate(s, t) {
    candidates.set(`${s},${t}`, [s, t]);
  }
  addCandidate(0n, 0n);

  for (let left = 0; left < 3; left += 1) {
    for (let right = left + 1; right < 3; right += 1) {
      const determinant = basisOne[left] * basisTwo[right]
        - basisTwo[left] * basisOne[right];
      if (determinant === 0n) continue;
      const sNumerator = -particular[left] * basisTwo[right]
        + basisTwo[left] * particular[right];
      const tNumerator = -basisOne[left] * particular[right]
        + particular[left] * basisOne[right];
      for (const s of nearbyIntegers(sNumerator, determinant)) {
        for (const t of nearbyIntegers(tNumerator, determinant)) addCandidate(s, t);
      }
    }
  }

  let best = null;
  for (const [s, t] of candidates.values()) {
    const coefficients = particular.map((value, index) => (
      value + s * basisOne[index] + t * basisTwo[index]
    ));
    const check = coefficients.reduce((sum, value, index) => sum + value * forms[index].B, 0n);
    if (check !== target) throw new Error('triple lattice construction failed');
    const boundLog = coefficientBoundLog(coefficients, forms, eta);
    if (best === null || boundLog < best.boundLog) best = { coefficients, boundLog };
  }
  return best;
}

function nearestQuotient(numerator, denominator) {
  const base = floorDiv(numerator, denominator);
  const candidates = [base - 1n, base, base + 1n, base + 2n];
  let best = candidates[0];
  let bestError = abs(numerator - best * denominator);
  for (const candidate of candidates.slice(1)) {
    const error = abs(numerator - candidate * denominator);
    if (error < bestError) {
      best = candidate;
      bestError = error;
    }
  }
  return best;
}

function balancedGcdChainRepresentation(forms, target) {
  const prefixGcds = [];
  let prefix = 0n;
  for (const form of forms) {
    prefix = gcd(prefix, form.B);
    prefixGcds.push(prefix);
  }
  if (target % prefixGcds[prefixGcds.length - 1] !== 0n) return null;

  const coefficients = Array(forms.length).fill(0n);
  let residual = target;
  for (let index = forms.length - 1; index >= 1; index -= 1) {
    const currentGcd = prefixGcds[index];
    const previousGcd = prefixGcds[index - 1];
    const modulus = previousGcd / currentGcd;
    const reducedCoefficient = forms[index].B / currentGcd;
    const reducedResidual = residual / currentGcd;
    let congruenceClass = 0n;
    if (modulus !== 1n) {
      const inverse = extendedGcd(reducedCoefficient, modulus).x;
      congruenceClass = positiveMod(reducedResidual * inverse, modulus);
    }

    const stepValue = modulus * forms[index].B;
    const centeredStep = nearestQuotient(
      residual - congruenceClass * forms[index].B,
      stepValue,
    );
    coefficients[index] = congruenceClass + centeredStep * modulus;
    residual -= coefficients[index] * forms[index].B;
    if (residual % previousGcd !== 0n) {
      throw new Error('balanced gcd-chain congruence failed');
    }
  }
  if (residual % forms[0].B !== 0n) {
    throw new Error('balanced gcd-chain final division failed');
  }
  coefficients[0] = residual / forms[0].B;
  const check = coefficients.reduce((sum, value, index) => sum + value * forms[index].B, 0n);
  if (check !== target) throw new Error('balanced gcd-chain representation failed');
  return coefficients;
}

function tailGcdChainRepresentation(forms, target) {
  const tailGcds = Array(forms.length);
  let tail = 0n;
  for (let index = forms.length - 1; index >= 0; index -= 1) {
    tail = gcd(tail, forms[index].B);
    tailGcds[index] = tail;
  }
  if (target % tailGcds[0] !== 0n) return null;

  const coefficients = Array(forms.length).fill(0n);
  let residual = target;
  for (let index = 0; index + 1 < forms.length; index += 1) {
    const currentGcd = tailGcds[index];
    const nextGcd = tailGcds[index + 1];
    const modulus = nextGcd / currentGcd;
    const reducedCoefficient = forms[index].B / currentGcd;
    const reducedResidual = residual / currentGcd;
    let congruenceClass = 0n;
    if (modulus !== 1n) {
      const inverse = extendedGcd(reducedCoefficient, modulus).x;
      congruenceClass = positiveMod(reducedResidual * inverse, modulus);
      if (2n * congruenceClass > modulus) congruenceClass -= modulus;
    }
    coefficients[index] = congruenceClass;
    residual -= congruenceClass * forms[index].B;
    if (residual % nextGcd !== 0n) {
      throw new Error('tail gcd-chain congruence failed');
    }
  }
  if (residual % forms.at(-1).B !== 0n) {
    throw new Error('tail gcd-chain final division failed');
  }
  coefficients[forms.length - 1] = residual / forms.at(-1).B;
  const check = coefficients.reduce((sum, value, index) => sum + value * forms[index].B, 0n);
  if (check !== target) throw new Error('tail gcd-chain representation failed');
  return coefficients;
}

function hybridGcdChainRepresentation(forms, target, cut) {
  if (cut < 0 || cut > forms.length) throw new Error('invalid hybrid cut');
  if (cut === 0) return balancedGcdChainRepresentation(forms, target);
  if (cut === forms.length) return tailGcdChainRepresentation(forms, target);

  const tailGcds = Array(forms.length);
  let tail = 0n;
  for (let index = forms.length - 1; index >= 0; index -= 1) {
    tail = gcd(tail, forms[index].B);
    tailGcds[index] = tail;
  }
  if (target % tailGcds[0] !== 0n) return null;

  const coefficients = Array(forms.length).fill(0n);
  let residual = target;
  for (let index = 0; index < cut; index += 1) {
    const currentGcd = tailGcds[index];
    const nextGcd = tailGcds[index + 1];
    const modulus = nextGcd / currentGcd;
    const reducedCoefficient = forms[index].B / currentGcd;
    const reducedResidual = residual / currentGcd;
    let congruenceClass = 0n;
    if (modulus !== 1n) {
      const inverse = extendedGcd(reducedCoefficient, modulus).x;
      congruenceClass = positiveMod(reducedResidual * inverse, modulus);
      if (2n * congruenceClass > modulus) congruenceClass -= modulus;
    }
    coefficients[index] = congruenceClass;
    residual -= congruenceClass * forms[index].B;
    if (residual % nextGcd !== 0n) throw new Error('hybrid prefix congruence failed');
  }

  const suffix = balancedGcdChainRepresentation(forms.slice(cut), residual);
  if (suffix === null) throw new Error('hybrid suffix unexpectedly insoluble');
  for (let index = 0; index < suffix.length; index += 1) {
    coefficients[cut + index] = suffix[index];
  }
  const check = coefficients.reduce((sum, value, index) => sum + value * forms[index].B, 0n);
  if (check !== target) throw new Error('hybrid gcd-chain representation failed');
  return coefficients;
}

function twoPrefixCvpRepresentation(forms, target, eta) {
  if (forms.length < 3) return null;
  let suffixGcd = 0n;
  for (const form of forms.slice(2)) suffixGcd = gcd(suffixGcd, form.B);
  const freeTail = {
    A: 0n,
    B: suffixGcd,
    index: 0,
    errorScaleLog: Number.NEGATIVE_INFINITY,
  };
  const prefix = bestTripleRepresentation([forms[0], forms[1], freeTail], target, eta);
  if (prefix === null) return null;

  const residual = prefix.coefficients[2] * suffixGcd;
  const suffix = balancedGcdChainRepresentation(forms.slice(2), residual);
  if (suffix === null) throw new Error('two-prefix CVP suffix unexpectedly insoluble');
  const coefficients = [prefix.coefficients[0], prefix.coefficients[1], ...suffix];
  const check = coefficients.reduce((sum, value, index) => sum + value * forms[index].B, 0n);
  if (check !== target) throw new Error('two-prefix CVP representation failed');
  return coefficients;
}

function printForms(count) {
  const forms = integerForms(count + 1);
  const tailGcds = Array(forms.length);
  let tail = 0n;
  for (let index = forms.length - 1; index >= 0; index -= 1) {
    tail = gcd(tail, forms[index].B);
    tailGcds[index] = tail;
  }
  console.log('index | -A/B | digits(B) | digits(gcd removed) | gcd(B_n,B_{n-1}) | prefix gcd | tail gcd digits');
  let previous = null;
  let cumulative = 0n;
  for (const form of forms) {
    const consecutiveGcd = previous === null ? 0n : gcd(form.B, previous.B);
    cumulative = gcd(cumulative, form.B);
    console.log([
      String(form.index).padStart(5),
      (-approximateRatio(form.A, form.B)).toFixed(12),
      String(String(abs(form.B)).length).padStart(9),
      String(String(abs(form.gcd)).length).padStart(19),
      consecutiveGcd.toString(),
      cumulative.toString(),
      String(tailGcds[form.index - 1].toString().length),
    ].join(' | '));
    previous = form;
  }
}

function searchPairs(decimalExponent, count, targetShift = 2) {
  const forms = integerForms(count + 1);
  const target = 10n ** BigInt(decimalExponent) - BigInt(targetShift);
  const smallRoot = 0.0008678029810592804;
  const eta = Math.exp(8) * smallRoot / 32;
  let best = null;
  let bestInteger = null;
  let validPairs = 0;
  let integerPairs = 0;

  for (let leftIndex = 0; leftIndex < forms.length; leftIndex += 1) {
    for (let rightIndex = leftIndex + 1; rightIndex < forms.length; rightIndex += 1) {
      const representation = bestPairRepresentation(
        forms[leftIndex], forms[rightIndex], target, eta,
      );
      if (representation !== null) {
        validPairs += 1;
        if (best === null || representation.boundLog < best.representation.boundLog) {
          best = {
            left: forms[leftIndex],
            right: forms[rightIndex],
            representation,
          };
        }
      }

      const integerRepresentation = bestIntegerPairRepresentation(
        forms[leftIndex], forms[rightIndex], target, eta,
      );
      if (integerRepresentation !== null) {
        integerPairs += 1;
        if (bestInteger === null || integerRepresentation.boundLog < bestInteger.representation.boundLog) {
          bestInteger = {
            left: forms[leftIndex],
            right: forms[rightIndex],
            representation: integerRepresentation,
          };
        }
      }
    }
  }

  console.log(`target: 10^${decimalExponent} - (${targetShift})`);
  console.log(`forms: 1..${count}`);
  console.log(`strict integer pairs: ${integerPairs}`);
  if (bestInteger !== null) {
    console.log(`best strict pair: ${bestInteger.left.index}, ${bestInteger.right.index}`);
    console.log(`strict log asymptotic error score: ${bestInteger.representation.boundLog}`);
    console.log(`strict score below zero: ${bestInteger.representation.boundLog < 0}`);
  }
  console.log(`pairs satisfying coefficient and constant-term integrality: ${validPairs}`);
  console.log(`normalized linear-form decay base eta: ${eta}`);
  if (best === null) {
    console.log('no two-form representation found');
    return;
  }
  console.log(`best pair: ${best.left.index}, ${best.right.index}`);
  console.log(`u digits: ${abs(best.representation.u).toString().length}`);
  console.log(`v digits: ${abs(best.representation.v).toString().length}`);
  console.log(`common B divisor digits: ${best.representation.divisor.toString().length}`);
  console.log(`log asymptotic error score: ${best.representation.boundLog}`);
  console.log(`score below zero: ${best.representation.boundLog < 0}`);
}

function searchTriples(decimalExponent, count, targetShift = -5) {
  const forms = integerForms(count + 1);
  const target = 10n ** BigInt(decimalExponent) - BigInt(targetShift);
  const smallRoot = 0.0008678029810592804;
  const eta = Math.exp(8) * smallRoot / 32;
  let validTriples = 0;
  let best = null;

  for (let first = 0; first < forms.length; first += 1) {
    for (let second = first + 1; second < forms.length; second += 1) {
      for (let third = second + 1; third < forms.length; third += 1) {
        const selected = [forms[first], forms[second], forms[third]];
        const representation = bestTripleRepresentation(selected, target, eta);
        if (representation === null) continue;
        validTriples += 1;
        if (best === null || representation.boundLog < best.representation.boundLog) {
          best = { selected, representation };
        }
      }
    }
  }

  console.log(`target: 10^${decimalExponent} - (${targetShift})`);
  console.log(`forms: 1..${count}`);
  console.log(`strict integer triples: ${validTriples}`);
  console.log(`normalized linear-form decay base eta: ${eta}`);
  if (best === null) {
    console.log('no three-form representation found');
    return;
  }
  console.log(`best triple: ${best.selected.map((form) => form.index).join(', ')}`);
  console.log(`coefficient digits: ${best.representation.coefficients.map((value) => abs(value).toString().length).join(', ')}`);
  console.log(`log asymptotic error score: ${best.representation.boundLog}`);
  console.log(`score below zero: ${best.representation.boundLog < 0}`);
}

function searchChains(decimalExponent, count, targetShift = -5) {
  const forms = integerForms(count + 1);
  const target = 10n ** BigInt(decimalExponent) - BigInt(targetShift);
  const smallRoot = 0.0008678029810592804;
  const eta = Math.exp(8) * smallRoot / 32;
  let best = null;
  const bestByStrategy = new Map();
  let validWindows = 0;

  for (let start = 0; start < forms.length; start += 1) {
    for (let end = start; end < forms.length; end += 1) {
      const selected = forms.slice(start, end + 1);
      const representations = [
        ['balanced-prefix', balancedGcdChainRepresentation(selected, target)],
        ['weighted-tail', tailGcdChainRepresentation(selected, target)],
      ];
      for (let cut = 1; cut < selected.length; cut += 1) {
        representations.push([
          `hybrid-cut-${cut}`,
          hybridGcdChainRepresentation(selected, target, cut),
        ]);
      }
      representations.push([
        'two-prefix-cvp',
        twoPrefixCvpRepresentation(selected, target, eta),
      ]);
      if (representations.every(([, coefficients]) => coefficients === null)) continue;
      validWindows += 1;
      for (const [strategy, coefficients] of representations) {
        if (coefficients === null) continue;
        const boundLog = coefficientBoundLog(coefficients, selected, eta);
        const strategyBest = bestByStrategy.get(strategy);
        if (strategyBest === undefined || boundLog < strategyBest) {
          bestByStrategy.set(strategy, boundLog);
        }
        if (best === null || boundLog < best.boundLog) {
          best = { start, end, selected, coefficients, boundLog, strategy };
        }
      }
    }
  }

  console.log(`target: 10^${decimalExponent} - (${targetShift})`);
  console.log(`forms: 1..${count}`);
  console.log(`contiguous windows with a strict representation: ${validWindows}`);
  console.log(`normalized linear-form decay base eta: ${eta}`);
  console.log('best score by strategy family:');
  for (const [strategy, boundLog] of [...bestByStrategy.entries()]
    .sort((left, right) => left[1] - right[1])
    .slice(0, 8)) {
    console.log(`${strategy}: ${boundLog}`);
  }
  if (best === null) {
    console.log('no balanced gcd-chain representation found');
    return;
  }
  const nonzero = best.coefficients
    .map((coefficient, index) => ({ coefficient, form: best.selected[index] }))
    .filter(({ coefficient }) => coefficient !== 0n);
  console.log(`best window: ${best.selected[0].index}..${best.selected.at(-1).index}`);
  console.log(`best chain strategy: ${best.strategy}`);
  console.log(`nonzero coefficients: ${nonzero.length}`);
  console.log(`nonzero index range: ${nonzero[0].form.index}..${nonzero.at(-1).form.index}`);
  console.log(`largest coefficient digits: ${Math.max(...nonzero.map(({ coefficient }) => abs(coefficient).toString().length))}`);
  const contributions = nonzero.map(({ coefficient, form }) => ({
    form,
    coefficient,
    logContribution: logAbsBigInt(coefficient)
      + form.index * Math.log(eta)
      + form.errorScaleLog,
  })).sort((left, right) => right.logContribution - left.logContribution);
  console.log('largest error-bound contributions:');
  for (const contribution of contributions.slice(0, 6)) {
    const coefficientText = contribution.coefficient.toString();
    console.log([
      `j=${contribution.form.index}`,
      `coefficient=${coefficientText.length <= 60 ? coefficientText : `[${abs(contribution.coefficient).toString().length} digits]`}`,
      `log contribution=${contribution.logContribution}`,
    ].join(' | '));
  }
  console.log(`log asymptotic error score: ${best.boundLog}`);
  console.log(`score below zero: ${best.boundLog < 0}`);
}

function strictUnitCoefficientCap(logWeight) {
  if (logWeight >= 0) return 0n;
  const threshold = Math.exp(-logWeight);
  if (!Number.isFinite(threshold) || threshold > Number.MAX_SAFE_INTEGER) return null;
  return BigInt(Math.max(0, Math.ceil(threshold) - 1));
}

function auditTwoPrefixObstruction(decimalExponent, count, targetShift = -5) {
  const forms = integerForms(count + 1);
  if (forms.length < 3) throw new Error('at least three forms are required');
  const target = 10n ** BigInt(decimalExponent) - BigInt(targetShift);
  const smallRoot = 0.0008678029810592804;
  const eta = Math.exp(8) * smallRoot / 32;
  const logWeights = forms.slice(0, 2).map((form) => (
    form.index * Math.log(eta) + form.errorScaleLog
  ));
  const caps = logWeights.map(strictUnitCoefficientCap);
  if (caps.some((cap) => cap === null)) {
    throw new Error('two-prefix coefficient cap is too large for exhaustive audit');
  }
  if (caps[0] > 1000000n) {
    throw new Error('first coefficient cap is too large for exhaustive audit');
  }

  let suffixGcd = 0n;
  for (const form of forms.slice(2)) suffixGcd = gcd(suffixGcd, form.B);
  const secondGcd = gcd(forms[1].B, suffixGcd);
  const modulus = suffixGcd / secondGcd;
  let inverse = 0n;
  if (modulus !== 1n) inverse = extendedGcd(forms[1].B / secondGcd, modulus).x;
  let witness = null;

  for (let first = -caps[0]; first <= caps[0]; first += 1n) {
    const residual = target - first * forms[0].B;
    if (residual % secondGcd !== 0n) continue;
    let second = 0n;
    if (modulus !== 1n) {
      second = positiveMod((residual / secondGcd) * inverse, modulus);
      if (2n * second > modulus) second -= modulus;
    }
    if (abs(second) > caps[1]) continue;
    witness = { first, second };
    break;
  }

  console.log(`target: 10^${decimalExponent} - (${targetShift})`);
  console.log(`forms audited: 1..${count}`);
  console.log(`tail gcd after first two forms: ${suffixGcd}`);
  console.log(`log weights: ${logWeights.join(', ')}`);
  console.log(`necessary coefficient caps for score < 0: ${caps.join(', ')}`);
  if (witness === null) {
    console.log('two-prefix obstruction: PROVED for this finite form family');
    console.log('no strict integer combination can have triangle score below zero');
  } else {
    console.log('two-prefix obstruction: inconclusive');
    console.log(`bounded congruence witness: c1=${witness.first}, c2=${witness.second}`);
  }
}

function printBoxAuditData(count) {
  const forms = integerForms(count + 1);
  const smallRoot = 0.0008678029810592804;
  const eta = Math.exp(8) * smallRoot / 32;
  const tailGcds = Array(forms.length);
  let tail = 0n;
  for (let index = forms.length - 1; index >= 0; index -= 1) {
    tail = gcd(tail, forms[index].B);
    tailGcds[index] = tail;
  }
  console.log('j | log weight | unit cap | tail gcd digits | next/current gcd ratio digits');
  for (let index = 0; index < forms.length; index += 1) {
    const form = forms[index];
    const logWeight = form.index * Math.log(eta) + form.errorScaleLog;
    const cap = strictUnitCoefficientCap(logWeight);
    const ratio = index + 1 < forms.length ? tailGcds[index + 1] / tailGcds[index] : 1n;
    console.log([
      form.index,
      logWeight.toFixed(6),
      cap === null ? '>2^53' : cap.toString(),
      tailGcds[index].toString().length,
      ratio.toString().length,
    ].join(' | '));
  }
}

function printJsonForms(count) {
  const forms = integerForms(count + 1);
  const smallRoot = 0.0008678029810592804;
  const eta = Math.exp(8) * smallRoot / 32;
  console.log(JSON.stringify(forms.map((form) => ({
    index: form.index,
    A: form.A.toString(),
    B: form.B.toString(),
    logWeight: form.index * Math.log(eta) + form.errorScaleLog,
  }))));
}

function auditForcedCoordinates(decimalExponent, count, targetShift = -5) {
  const forms = integerForms(count + 1);
  const target = 10n ** BigInt(decimalExponent) - BigInt(targetShift);
  const smallRoot = 0.0008678029810592804;
  const eta = Math.exp(8) * smallRoot / 32;
  const prefixGcds = Array(forms.length);
  const suffixGcds = Array(forms.length);
  let running = 0n;
  for (let index = 0; index < forms.length; index += 1) {
    running = gcd(running, forms[index].B);
    prefixGcds[index] = running;
  }
  running = 0n;
  for (let index = forms.length - 1; index >= 0; index -= 1) {
    running = gcd(running, forms[index].B);
    suffixGcds[index] = running;
  }

  const forced = [];
  for (let index = 0; index < forms.length; index += 1) {
    const leftGcd = index === 0 ? 0n : prefixGcds[index - 1];
    const rightGcd = index + 1 === forms.length ? 0n : suffixGcds[index + 1];
    const otherGcd = gcd(leftGcd, rightGcd);
    const common = gcd(forms[index].B, otherGcd);
    if (target % common !== 0n) {
      throw new Error('full coefficient equation is insoluble');
    }
    const modulus = otherGcd / common;
    let minimumCoefficient = 0n;
    if (modulus !== 1n) {
      const reducedCoefficient = forms[index].B / common;
      const reducedTarget = target / common;
      const inverse = extendedGcd(reducedCoefficient, modulus).x;
      minimumCoefficient = positiveMod(reducedTarget * inverse, modulus);
      if (2n * minimumCoefficient > modulus) minimumCoefficient -= modulus;
    }
    const logWeight = forms[index].index * Math.log(eta) + forms[index].errorScaleLog;
    const logContribution = minimumCoefficient === 0n
      ? Number.NEGATIVE_INFINITY
      : logAbsBigInt(minimumCoefficient) + logWeight;
    forced.push({
      index: forms[index].index,
      otherGcdDigits: otherGcd.toString().length,
      modulusDigits: modulus.toString().length,
      minimumCoefficient,
      logContribution,
    });
  }
  forced.sort((left, right) => right.logContribution - left.logContribution);

  console.log(`target: 10^${decimalExponent} - (${targetShift})`);
  console.log(`forms audited: 1..${count}`);
  console.log('largest individually forced coordinate contributions:');
  for (const item of forced.slice(0, 12)) {
    const coefficientText = item.minimumCoefficient.toString();
    console.log([
      `j=${item.index}`,
      `min coefficient=${coefficientText.length <= 70 ? coefficientText : `[${abs(item.minimumCoefficient).toString().length} digits]`}`,
      `other gcd digits=${item.otherGcdDigits}`,
      `modulus digits=${item.modulusDigits}`,
      `log contribution=${item.logContribution}`,
    ].join(' | '));
  }
  const obstruction = forced[0];
  console.log(`forced-coordinate lower bound on triangle score: ${obstruction.logContribution}`);
  console.log(`score below zero impossible for this finite family: ${obstruction.logContribution >= 0}`);
}

function auditAnchoredPairObstructions(decimalExponent, count, targetShift = -5, anchorIndex = 1) {
  const forms = integerForms(count + 1);
  const target = 10n ** BigInt(decimalExponent) - BigInt(targetShift);
  const smallRoot = 0.0008678029810592804;
  const eta = Math.exp(8) * smallRoot / 32;
  const anchorPosition = forms.findIndex((form) => form.index === anchorIndex);
  if (anchorPosition < 0) throw new Error('anchor form is outside the family');
  const anchor = forms[anchorPosition];
  const anchorLogWeight = anchor.index * Math.log(eta) + anchor.errorScaleLog;
  const anchorCap = strictUnitCoefficientCap(anchorLogWeight);
  if (anchorCap === null || anchorCap > 1000000n) {
    throw new Error('anchor coefficient cap is too large for exhaustive pair audit');
  }

  const results = [];
  for (let partnerPosition = 0; partnerPosition < forms.length; partnerPosition += 1) {
    if (partnerPosition === anchorPosition) continue;
    const partner = forms[partnerPosition];
    let otherGcd = 0n;
    for (let index = 0; index < forms.length; index += 1) {
      if (index === anchorPosition || index === partnerPosition) continue;
      otherGcd = gcd(otherGcd, forms[index].B);
    }
    const divisor = gcd(partner.B, otherGcd);
    const modulus = otherGcd / divisor;
    let inverse = 0n;
    if (modulus !== 1n) {
      inverse = extendedGcd(partner.B / divisor, modulus).x;
    }
    const partnerLogWeight = partner.index * Math.log(eta) + partner.errorScaleLog;
    let best = null;
    for (let anchorCoefficient = -anchorCap;
      anchorCoefficient <= anchorCap;
      anchorCoefficient += 1n) {
      const residual = target - anchorCoefficient * anchor.B;
      if (residual % divisor !== 0n) continue;
      let partnerCoefficient = 0n;
      if (modulus !== 1n) {
        partnerCoefficient = positiveMod((residual / divisor) * inverse, modulus);
        if (2n * partnerCoefficient > modulus) partnerCoefficient -= modulus;
      }
      const boundLog = logSumExp([
        anchorCoefficient === 0n
          ? Number.NEGATIVE_INFINITY
          : logAbsBigInt(anchorCoefficient) + anchorLogWeight,
        partnerCoefficient === 0n
          ? Number.NEGATIVE_INFINITY
          : logAbsBigInt(partnerCoefficient) + partnerLogWeight,
      ]);
      if (best === null || boundLog < best.boundLog) {
        best = { anchorCoefficient, partnerCoefficient, boundLog };
      }
    }
    if (best !== null) {
      results.push({
        partnerIndex: partner.index,
        otherGcdDigits: otherGcd.toString().length,
        modulusDigits: modulus.toString().length,
        ...best,
      });
    }
  }
  results.sort((left, right) => right.boundLog - left.boundLog);

  console.log(`target: 10^${decimalExponent} - (${targetShift})`);
  console.log(`forms audited: 1..${count}`);
  console.log(`anchor index and necessary cap: ${anchorIndex}, ${anchorCap}`);
  console.log('strongest anchored-pair lower bounds:');
  for (const item of results.slice(0, 15)) {
    console.log([
      `pair=${anchorIndex},${item.partnerIndex}`,
      `coefficients=${item.anchorCoefficient},${item.partnerCoefficient}`,
      `other gcd digits=${item.otherGcdDigits}`,
      `modulus digits=${item.modulusDigits}`,
      `log lower bound=${item.boundLog}`,
    ].join(' | '));
  }
  const obstruction = results[0];
  console.log(`best anchored-pair obstruction: ${obstruction.boundLog}`);
  console.log(`score below zero impossible for this finite family: ${obstruction.boundLog >= 0}`);
}

function logGamma(value) {
  const coefficients = [
    0.99999999999980993,
    676.5203681218851,
    -1259.1392167224028,
    771.32342877765313,
    -176.61502916214059,
    12.507343278686905,
    -0.13857109526572012,
    9.9843695780195716e-6,
    1.5056327351493116e-7,
  ];
  if (value < 0.5) {
    return Math.log(Math.PI) - Math.log(Math.sin(Math.PI * value)) - logGamma(1 - value);
  }
  let shifted = value - 1;
  let sum = coefficients[0];
  for (let index = 1; index < coefficients.length; index += 1) {
    sum += coefficients[index] / (shifted + index);
  }
  const base = shifted + 7.5;
  return 0.5 * Math.log(2 * Math.PI)
    + (shifted + 0.5) * Math.log(base)
    - base
    + Math.log(sum);
}

function printWeightedLatticeGeometry(count, decimalExponent = null, targetShift = -5) {
  const forms = integerForms(count + 1);
  const smallRoot = 0.0008678029810592804;
  const eta = Math.exp(8) * smallRoot / 32;
  let coefficientGcd = 0n;
  for (const form of forms) coefficientGcd = gcd(coefficientGcd, form.B);
  const logWeights = forms.map((form) => (
    form.index * Math.log(eta) + form.errorScaleLog
  ));
  const normalTerms = forms.map((form, index) => (
    2 * (logAbsBigInt(form.B / coefficientGcd) - logWeights[index])
  ));
  const logNormal = 0.5 * logSumExp(normalTerms);
  const logCovolume = logWeights.reduce((sum, value) => sum + value, 0) + logNormal;
  const dimension = forms.length - 1;
  const logUnitBallVolume = (dimension / 2) * Math.log(Math.PI)
    - logGamma(dimension / 2 + 1);
  const gaussianL2LogRadius = (logCovolume - logUnitBallVolume) / dimension;
  const sphericalL1LogRadius = gaussianL2LogRadius
    + 0.5 * Math.log(2 * dimension / Math.PI);

  console.log(`forms: 1..${count}`);
  console.log(`kernel dimension: ${dimension}`);
  console.log(`coefficient gcd: ${coefficientGcd}`);
  console.log(`log weighted-kernel covolume: ${logCovolume}`);
  console.log(`log Euclidean unit-ball volume: ${logUnitBallVolume}`);
  console.log(`Gaussian-heuristic log L2 closest radius: ${gaussianL2LogRadius}`);
  console.log(`spherical conversion to expected log L1 radius: ${sphericalL1LogRadius}`);
  console.log(`heuristic negative L1 score: ${sphericalL1LogRadius < 0}`);
  if (decimalExponent !== null) {
    const target = 10n ** BigInt(decimalExponent) - BigInt(targetShift);
    const logTarget = logAbsBigInt(target);
    const logPerpendicularDistance = logTarget - logAbsBigInt(coefficientGcd) - logNormal;
    const continuousL1LogMinimum = logTarget + Math.min(...forms.map((form, index) => (
      logWeights[index] - logAbsBigInt(form.B)
    )));
    const affineL2Heuristic = 0.5 * logSumExp([
      2 * logPerpendicularDistance,
      2 * gaussianL2LogRadius,
    ]);
    console.log(`target: 10^${decimalExponent} - (${targetShift})`);
    console.log(`log continuous weighted-L2 perpendicular distance: ${logPerpendicularDistance}`);
    console.log(`log continuous weighted-L1 minimum: ${continuousL1LogMinimum}`);
    console.log(`affine Gaussian-heuristic log L2 radius: ${affineL2Heuristic}`);
  }
}

function usage() {
  console.log([
    'Usage:',
    '  node pi-linear-form-synth.js forms COUNT',
    '  node pi-linear-form-synth.js pairs DECIMAL_EXPONENT FORM_COUNT [TARGET_SHIFT]',
    '  node pi-linear-form-synth.js triples DECIMAL_EXPONENT FORM_COUNT [TARGET_SHIFT]',
    '  node pi-linear-form-synth.js chains DECIMAL_EXPONENT FORM_COUNT [TARGET_SHIFT]',
    '  node pi-linear-form-synth.js obstruction DECIMAL_EXPONENT FORM_COUNT [TARGET_SHIFT]',
    '  node pi-linear-form-synth.js boxdata FORM_COUNT',
    '  node pi-linear-form-synth.js json FORM_COUNT',
    '  node pi-linear-form-synth.js forced DECIMAL_EXPONENT FORM_COUNT [TARGET_SHIFT]',
    '  node pi-linear-form-synth.js pair-obstruction DECIMAL_EXPONENT FORM_COUNT [TARGET_SHIFT] [ANCHOR_INDEX]',
    '  node pi-linear-form-synth.js geometry FORM_COUNT [DECIMAL_EXPONENT] [TARGET_SHIFT]',
  ].join('\n'));
}

const args = process.argv.slice(2);
try {
  if (args.length === 2 && args[0] === 'forms') {
    printForms(Number(args[1]));
  } else if ((args.length === 3 || args.length === 4) && args[0] === 'pairs') {
    searchPairs(Number(args[1]), Number(args[2]), args.length === 4 ? Number(args[3]) : 2);
  } else if ((args.length === 3 || args.length === 4) && args[0] === 'triples') {
    searchTriples(Number(args[1]), Number(args[2]), args.length === 4 ? Number(args[3]) : -5);
  } else if ((args.length === 3 || args.length === 4) && args[0] === 'chains') {
    searchChains(Number(args[1]), Number(args[2]), args.length === 4 ? Number(args[3]) : -5);
  } else if ((args.length === 3 || args.length === 4) && args[0] === 'obstruction') {
    auditTwoPrefixObstruction(
      Number(args[1]),
      Number(args[2]),
      args.length === 4 ? Number(args[3]) : -5,
    );
  } else if (args.length === 2 && args[0] === 'boxdata') {
    printBoxAuditData(Number(args[1]));
  } else if (args.length === 2 && args[0] === 'json') {
    printJsonForms(Number(args[1]));
  } else if ((args.length === 3 || args.length === 4) && args[0] === 'forced') {
    auditForcedCoordinates(
      Number(args[1]),
      Number(args[2]),
      args.length === 4 ? Number(args[3]) : -5,
    );
  } else if (args.length >= 3 && args.length <= 5 && args[0] === 'pair-obstruction') {
    auditAnchoredPairObstructions(
      Number(args[1]),
      Number(args[2]),
      args.length >= 4 ? Number(args[3]) : -5,
      args.length === 5 ? Number(args[4]) : 1,
    );
  } else if (args.length >= 2 && args.length <= 4 && args[0] === 'geometry') {
    printWeightedLatticeGeometry(
      Number(args[1]),
      args.length >= 3 ? Number(args[2]) : null,
      args.length === 4 ? Number(args[3]) : -5,
    );
  } else {
    usage();
    process.exitCode = 1;
  }
} catch (error) {
  console.error(error.stack || error.message);
  process.exitCode = 1;
}
