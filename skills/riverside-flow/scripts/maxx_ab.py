"""Offline A/B decision helper; no analytics calls, publication, or scheduling."""
import argparse
import json
import sys

METRICS = {"qualified_inquiries", "booking_requests", "newsletter_signups",
           "brief_downloads", "completed_views"}

def evaluate(data):
    if not isinstance(data, dict) or set(data) != {"experiment_id", "metric", "window_hours",
            "same_audience", "same_window", "one_variable", "a", "b"}:
        raise ValueError("invalid experiment schema")
    if not isinstance(data["experiment_id"], str) or not data["experiment_id"].strip():
        raise ValueError("experiment ID required")
    if data["metric"] not in METRICS or data["window_hours"] not in (24, 72, 168):
        raise ValueError("invalid metric or window")
    for key in ("same_audience", "same_window", "one_variable"):
        if type(data[key]) is not bool:
            raise ValueError("comparison gates must be boolean")
    rates = {}
    for key in ("a", "b"):
        arm = data[key]
        if not isinstance(arm, dict) or set(arm) != {"exposures", "events"}:
            raise ValueError("invalid arm")
        n, k = arm["exposures"], arm["events"]
        if type(n) is not int or type(k) is not int or not 0 <= k <= n:
            raise ValueError("counts must be nonnegative integers; unique events <= exposures")
        rates[key] = k / n if n else None
    result = {"experiment_id": data["experiment_id"], "metric": data["metric"],
              "window_hours": data["window_hours"], "rates": rates,
              "decision": "INCONCLUSIVE", "publish_authorized": False}
    if not all(data[key] for key in ("same_audience", "same_window", "one_variable")):
        result.update(decision="RETEST", reason="Comparison gates not met")
    elif data["window_hours"] < 168:
        result["reason"] = "Interim observation only; wait for seven-day window"
    elif min(data["a"]["exposures"], data["b"]["exposures"]) < 100 or min(
            data["a"]["events"], data["b"]["events"]) < 5:
        result["reason"] = "Pilot sample floor not met"
    else:
        a, b = rates["a"], rates["b"]
        if abs(a - b) < 0.02 or max(a, b) < 1.2 * min(a, b):
            result["reason"] = "Practical lift threshold not met"
        else:
            result.update(decision="KEEP_A" if a > b else "KEEP_B",
                          reason="Directional pilot signal; not statistical significance or causal proof")
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("metrics")
    args = parser.parse_args()
    try:
        with open(args.metrics, encoding="utf-8") as handle:
            print(json.dumps(evaluate(json.load(handle)), indent=2))
    except (OSError, ValueError, TypeError):
        print("Experiment rejected; check the metrics contract.", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
