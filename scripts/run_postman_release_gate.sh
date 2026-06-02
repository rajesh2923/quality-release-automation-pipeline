#!/bin/bash
set -e

echo "Running Postman/Newman API Release Gate..."
npm run test:postman

echo "Postman/Newman release gate completed successfully."
