"""Capture reproducible Milestone 1 live HTTP evidence."""

import json
import subprocess
import sys
from http.server import ThreadingHTTPServer
from pathlib import Path
from runpy import run_path
from threading import Thread

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "docs/milestones/M01/evidence"

SCENARIOS = [
    ("healthy", "/healthy", 2.0, 0, "healthy", None),
    ("unhealthy", "/unhealthy", 2.0, 1, "unhealthy", None),
    ("redirect", "/redirect", 2.0, 1, "unhealthy", None),
    ("timeout", "/slow", 0.05, 1, "unhealthy", "timeout"),
]


def main() -> None:
    handler = run_path(str(ROOT / "scripts/local_demo_server.py"))["DemoHandler"]

    server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = Thread(target=server.serve_forever, daemon=True)

    thread.start()

    records = []

    try:
        base_url = f"http://127.0.0.1:{server.server_address[1]}"

        for name, path, timeout, exit_code, status, error in SCENARIOS:
            process = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "uptimeledger.cli",
                    "--monitor-id",
                    "demo-api",
                    "--url",
                    base_url + path,
                    "--timeout",
                    str(timeout),
                ],
                capture_output=True,
                text=True,
                check=False,
                timeout=10,
            )

            result = json.loads(process.stdout)

            assert process.returncode == exit_code, name
            assert result["status"] == status, name
            assert result["error_type"] == error, name

            records.append(
                {
                    "scenario": name,
                    "exit_code": process.returncode,
                    "result": result,
                }
            )

            print(f"{name}: verified")

    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=2)

    EVIDENCE.mkdir(parents=True, exist_ok=True)

    output = EVIDENCE / "local-demo-results.json"
    output.write_text(
        json.dumps(records, indent=2) + "\n",
        encoding="utf-8",
    )

    print(f"Saved verified evidence to {output}")


if __name__ == "__main__":
    main()
