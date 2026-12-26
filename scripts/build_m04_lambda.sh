#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")/.."

if [[ $# -ne 1 ]]; then
    printf 'Usage: %s OUTPUT_DIRECTORY\n' "$0" >&2
    exit 2
fi

mkdir -p "$1"
output_dir="$(realpath "$1")"

archive="$output_dir/uptimeledger-m04-processor.zip"

test ! -e "$archive"

work="$(mktemp -d)"
trap 'rm -rf -- "$work"' EXIT

mkdir -p "$work/site"

uv lock --check

uv export \
    --locked \
    --no-dev \
    --no-emit-project \
    --format requirements-txt \
    --output-file "$work/requirements.txt" \
    > /dev/null

uv pip install \
    --python .venv/bin/python \
    --python-platform x86_64-manylinux_2_34 \
    --only-binary :all: \
    --require-hashes \
    --target "$work/site" \
    -r "$work/requirements.txt"

cp -R src/uptimeledger "$work/site/"

export AWS_EC2_METADATA_DISABLED=true

.venv/bin/python -I -S - "$work/site" <<'PY'
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()

sys.path.insert(0, str(root))

import boto3
import httpx
from uptimeledger.lambda_handler import lambda_handler

assert sys.version_info[:2] == (3, 15)
assert callable(lambda_handler)

assert Path(boto3.__file__).resolve().is_relative_to(root)
assert Path(httpx.__file__).resolve().is_relative_to(root)

print("Isolated Lambda package import: PASS")
PY

.venv/bin/python - "$work/site" "$archive" <<'PY'
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(sys.argv[1])
target = Path(sys.argv[2])

files = sorted(
    path
    for path in root.rglob("*")
    if path.is_file()
    and "__pycache__" not in path.parts
    and path.suffix != ".pyc"
)

with ZipFile(target, "w") as archive:
    for path in files:
        name = path.relative_to(root).as_posix()
        info = ZipInfo(name)
        info.compress_type = ZIP_DEFLATED
        info.external_attr = 0o100644 << 16

        archive.writestr(
            info,
            path.read_bytes(),
        )

with ZipFile(target) as archive:
    names = set(archive.namelist())

    assert "uptimeledger/lambda_handler.py" in names
    assert "uptimeledger/processor.py" in names
    assert "uptimeledger/dynamodb_store.py" in names
    assert "boto3/__init__.py" in names
    assert "botocore/__init__.py" in names
    assert "httpx/__init__.py" in names
    assert archive.testzip() is None

    unpacked = sum(
        entry.file_size
        for entry in archive.infolist()
    )

    assert unpacked < 250 * 1024 * 1024

print(f"Archive files: {len(files)}")
print(f"Compressed bytes: {target.stat().st_size}")
print(f"Uncompressed bytes: {unpacked}")
print("ZIP verification: PASS")
PY

printf '\n=== PACKAGE SHA256 ===\n'

sha256sum "$archive"

printf '\nArtifact: %s\n' "$archive"
