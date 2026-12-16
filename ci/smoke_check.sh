#!/bin/bash
set -e
mkdir -p ci-output

docker run --rm \
  -v "$PWD/ci:/app/ci:ro" \
  -v "$PWD/ci-output:/app/output" \
  calculator:ci \
  ci/smoke_input.csv output/actual_output.csv

diff -u ci/expected_output.csv <(tr -d '\r' < ci-output/actual_output.csv)

echo "SMOKE TEST PASSED"

