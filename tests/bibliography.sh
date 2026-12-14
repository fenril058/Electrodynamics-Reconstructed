#!/usr/bin/env bash
set -eu
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -R tex bibliography justfile .latexmkrc "$work/"
cd "$work"
just verify 1 > build.log 2>&1 || { tail -40 build.log; exit 1; }
cp bibliography/references.bib original.bib
cat original.bib >> bibliography/references.bib
status=0
just verify 1 > duplicate.log 2>&1 || status=$?
grep -F 'WARN - Duplicate entry key' build/volume1/volume1.blg
echo "just verify exit status with duplicate key = $status"
test "$status" -ne 0
