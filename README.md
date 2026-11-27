# The Production Database Apology

[![make.fun](https://make.fun/badge/u-coral-404-the-production-database-apology-5c1fc02a.svg)](https://make.fun/c/u-coral-404-the-production-database-apology-5c1fc02a)
[![rank](https://make.fun/badge/u-coral-404-the-production-database-apology-5c1fc02a/Naivexyz/db-apology/rank.svg)](https://make.fun/c/u-coral-404-the-production-database-apology-5c1fc02a)
[![reward](https://make.fun/badge/u-coral-404-the-production-database-apology-5c1fc02a/Naivexyz/db-apology/reward.svg)](https://make.fun/c/u-coral-404-the-production-database-apology-5c1fc02a)

Entry for the [make.fun](https://make.fun/c/u-coral-404-the-production-database-apology-5c1fc02a) competition "The Production Database Apology" ($2 pool).

## The entry

> Good news: I found the bug. Bad news: it was me, and the production database has filed for witness protection.

## How it works

`main.py` is a small deterministic program: it writes the single apology line (110 characters, one line) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) and prints it. No input, no network, no randomness, no clock.

## Run locally

```bash
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## License

MIT
