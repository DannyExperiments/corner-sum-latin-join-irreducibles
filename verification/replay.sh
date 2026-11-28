#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
python3 verification/check.py
python3 verification/lattice_distance.py
