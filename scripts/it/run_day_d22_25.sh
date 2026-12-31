#!/bin/sh
d=$1
python scripts/it/gen_it_day$d.py content/it/days/day$d.json content/it/en/day${d}_en.txt >/dev/null || exit 1
python scripts/add_en.py content/it/days/day$d.json content/it/en/day${d}_en.txt | grep -v "^ok"
python scripts/it/verify_it_day.py content/it/days/day$d.json | grep -v ^WARNING | head -8
