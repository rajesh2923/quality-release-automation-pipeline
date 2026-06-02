#!/bin/bash
set -e

echo "Running JMeter Performance Release Gate..."

mkdir -p reports/jmeter
rm -rf reports/jmeter/html-report reports/jmeter/results.jtl

jmeter -n \
  -t performance/jmeter/release_gate_performance.jmx \
  -l reports/jmeter/results.jtl \
  -e \
  -o reports/jmeter/html-report

echo "JMeter performance release gate completed successfully."
echo "Report: reports/jmeter/html-report/index.html"
