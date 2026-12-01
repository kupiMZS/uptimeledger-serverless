"""Command-line interface for UptimeLedger."""

import argparse
import json
from dataclasses import asdict

from uptimeledger.checker import check_endpoint


def main(argv: list[str] | None = None) -> int:
    """Run a health check and print structured JSON."""

    parser = argparse.ArgumentParser(
        description="UptimeLedger local HTTP monitoring tool"
    )

    parser.add_argument(
        "--monitor-id",
        required=True,
        help="Unique identifier for the monitored service",
    )

    parser.add_argument(
        "--url",
        required=True,
        help="Approved localhost HTTP endpoint",
    )

    parser.add_argument(
        "--timeout",
        type=float,
        default=2.0,
        help="HTTP timeout in seconds (default: 2)",
    )

    args = parser.parse_args(argv)

    try:
        result = check_endpoint(
            monitor_id=args.monitor_id,
            url=args.url,
            timeout_seconds=args.timeout,
        )
    except ValueError as exc:
        parser.error(str(exc))

    print(json.dumps(asdict(result), indent=2))

    return 0 if result.status == "healthy" else 1


if __name__ == "__main__":
    raise SystemExit(main())
