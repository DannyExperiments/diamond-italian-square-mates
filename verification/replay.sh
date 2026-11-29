#!/bin/sh
set -eu
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -IB verification/check_construction.py object/construction.json --limit 67 > "$tmp/family.json"
diff -u receipts/through67.json "$tmp/family.json"
python3 -IB verification/order_five_recount.py > "$tmp/five.txt"
diff -u receipts/order_five_recount.txt "$tmp/five.txt"
