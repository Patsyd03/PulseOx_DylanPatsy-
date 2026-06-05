#!/usr/bin/env python3
"""Simple pulse oximeter reading evaluator."""

from __future__ import annotations

import argparse


def classify_spo2(spo2: float) -> str:
    if spo2 >= 95:
        return "normal"
    if spo2 >= 90:
        return "low"
    return "critical"


def classify_pulse(pulse: float) -> str:
    if 60 <= pulse <= 100:
        return "normal"
    if pulse < 60:
        return "low"
    return "high"


def evaluate_reading(spo2: float, pulse: float) -> dict[str, str]:
    if not 0 <= spo2 <= 100:
        raise ValueError("SpO2 must be between 0 and 100.")
    if pulse <= 0:
        raise ValueError("Pulse must be greater than 0.")

    spo2_status = classify_spo2(spo2)
    pulse_status = classify_pulse(pulse)
    overall = "stable" if spo2_status == "normal" and pulse_status == "normal" else "needs attention"

    return {
        "spo2_status": spo2_status,
        "pulse_status": pulse_status,
        "overall_status": overall,
    }


def _resolve_inputs(args: argparse.Namespace) -> tuple[float, float]:
    spo2 = args.spo2 if args.spo2 is not None else args.spo2_positional
    pulse = args.pulse if args.pulse is not None else args.pulse_positional

    if spo2 is None or pulse is None:
        raise ValueError("Provide both SpO2 and pulse values.")

    return spo2, pulse


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate pulse oximeter readings.")
    parser.add_argument("spo2_positional", nargs="?", type=float, help="SpO2 percentage.")
    parser.add_argument("pulse_positional", nargs="?", type=float, help="Pulse in bpm.")
    parser.add_argument("--spo2", type=float, help="SpO2 percentage.")
    parser.add_argument("--pulse", type=float, help="Pulse in bpm.")
    args = parser.parse_args()

    try:
        spo2, pulse = _resolve_inputs(args)
        result = evaluate_reading(spo2, pulse)
    except ValueError as exc:
        parser.error(str(exc))
        return 2

    print(f"SpO2: {spo2:.1f}% ({result['spo2_status']})")
    print(f"Pulse: {pulse:.1f} bpm ({result['pulse_status']})")
    print(f"Overall: {result['overall_status']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
