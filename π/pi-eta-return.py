#!/usr/bin/env python3
"""Audit a pi-free Dedekind-eta phase lift for decimal returns of pi."""

from __future__ import annotations

import argparse

import mpmath as mp


def centered_angle(value: mp.mpf | mp.mpc) -> mp.mpf:
    return mp.arg(mp.exp(mp.j * value))


def euler_log_tail_bound(sigma: mp.mpf, terms: int) -> mp.mpf:
    first = mp.exp(-(terms + 1) * sigma)
    return first / ((1 - mp.exp(-sigma)) * (1 - first))


def required_terms(sigma: mp.mpf, tolerance: mp.mpf) -> int:
    ratio = mp.exp(-sigma)
    estimate = int(
        mp.ceil(mp.log(tolerance * (1 - ratio) / 2) / mp.log(ratio))
    )
    terms = max(1, estimate)
    while euler_log_tail_bound(sigma, terms) > tolerance:
        terms += 1
    while terms > 1 and euler_log_tail_bound(sigma, terms - 1) <= tolerance:
        terms -= 1
    return terms


def eta_lift_log(
    a_parameter: int,
    multiplier: int,
    tolerance: mp.mpf,
    max_terms: int,
) -> tuple[mp.mpc, int, mp.mpf]:
    t_value = 1 / (mp.mpf(a_parameter) + 12 * mp.j * multiplier)
    sigma = mp.re(t_value)
    terms = required_terms(sigma, tolerance)
    if terms > max_terms:
        raise RuntimeError(
            f"requested audit needs {terms} product terms; "
            f"increase --max-terms above {max_terms}"
        )

    logarithm = -t_value / 24
    for index in range(1, terms + 1):
        logarithm += mp.log(1 + mp.exp(-index * t_value))
    return logarithm, terms, euler_log_tail_bound(sigma, terms)


def modular_correction_bound(a_parameter: int) -> mp.mpf:
    first_scale = 2 * mp.pi**2 * a_parameter

    def bound(scale: mp.mpf) -> mp.mpf:
        decay = mp.exp(-scale)
        return decay / (1 - decay) ** 2

    return bound(first_scale) + bound(2 * first_scale)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("positions", nargs="*", type=int, default=[1, 2])
    parser.add_argument("--digits", type=int, default=40)
    parser.add_argument("--max-terms", type=int, default=2_000_000)
    args = parser.parse_args()

    if not args.positions or min(args.positions) < 1:
        raise SystemExit("decimal positions must be positive")
    if args.digits < 10:
        raise SystemExit("digits must be at least 10")

    mp.mp.dps = args.digits + 25
    tolerance = mp.power(10, -(args.digits + 8))

    print(
        "eta-return audits "
        "(M, main terms, calibration terms, eta distance, actual distance, "
        "certified comparison bound)"
    )
    for position in args.positions:
        decimal_multiplier = 10**position
        a_parameter = 12 * decimal_multiplier

        main_log, main_terms, main_tail = eta_lift_log(
            a_parameter,
            decimal_multiplier,
            tolerance,
            args.max_terms,
        )
        calibration_log, calibration_terms, calibration_tail = eta_lift_log(
            a_parameter,
            2,
            tolerance,
            args.max_terms,
        )

        lifted_phase = centered_angle(
            mp.im(main_log) - mp.im(calibration_log)
        )
        angular_distance = min(
            abs(lifted_phase),
            abs(centered_angle(lifted_phase - mp.pi)),
        )
        eta_distance = angular_distance / mp.pi

        target = (decimal_multiplier - 2) * mp.pi
        actual_distance = abs(target - mp.nint(target))

        correction = modular_correction_bound(a_parameter)
        comparison_bound = (
            main_tail + calibration_tail + 2 * correction
        ) / mp.pi

        print(
            position,
            main_terms,
            calibration_terms,
            mp.nstr(eta_distance, args.digits),
            mp.nstr(actual_distance, args.digits),
            mp.nstr(comparison_bound, 8),
        )


if __name__ == "__main__":
    main()
