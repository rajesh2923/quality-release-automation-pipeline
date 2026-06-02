#!/bin/bash
set -e

echo "Running PyTest UI + API Release Gates..."
pytest tests/ui tests/api --headless

echo "PyTest release gates completed successfully."
