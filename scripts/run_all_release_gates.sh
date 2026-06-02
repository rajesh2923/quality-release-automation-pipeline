#!/bin/bash
set -e

echo "=========================================="
echo "QUALITY RELEASE AUTOMATION PIPELINE"
echo "Running All Release Quality Gates"
echo "=========================================="

echo ""
echo "Gate 1: PyTest UI + API Tests"
./scripts/run_pytest_release_gates.sh

echo ""
echo "Gate 2: Postman/Newman API Tests"
./scripts/run_postman_release_gate.sh

echo ""
echo "Gate 3: JMeter Performance Smoke Tests"
./scripts/run_jmeter_release_gate.sh

echo ""
echo "=========================================="
echo "ALL RELEASE GATES PASSED"
echo "Application is ready for release validation."
echo "=========================================="
