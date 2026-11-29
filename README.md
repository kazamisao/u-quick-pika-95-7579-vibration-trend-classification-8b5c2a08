# Vibration Trend Classification and Onset Estimation

Entry for the make.fun bounty
`u-quick-pika-95-7579-vibration-trend-classification-8b5c2a08` ($20, winner-takes-all).

## What it does

`main.py` (Python 3.13, stdlib only) reads one JSON line
`{timestamps, values}` from `MAKEFUN_INPUT_DIR` (default `/input`) and writes
one JSON line `{label, onset_time}` to `MAKEFUN_OUTPUT_DIR` (default
`/output`), same stem.

Labels: `sustained_rise`, `step_stable`, `spike_recovery`, `no_change`,
`insufficient_data`.

## Method

Robust shape matching on log-values, not threshold onset detection:

1. Conservative floor detection (largest log-gap, ratio >= 5x); weak
   separation keeps the readings as the operating level.
2. Rules A/B on active readings first (glitches kept): fewer than 15 active
   readings or active span under 14 days means `insufficient_data`.
3. Isolated single-reading glitches removed (>6x from both neighbours).
4. Summarised into <= 96 sequential blocks (block max + 0.65-quantile).
5. Four templates fitted with trimmed residuals and a complexity penalty:
   constant; rise (log-of-linear shapes, p in {0.5, 1, 2}); step/ramp to a
   plateau; spike (plateau with fast edges). Onset searched over block times.
6. Onset refined from the raw readings: first reading crossing the
   pre-onset baseline + threshold, confirmed by the following readings
   (a slow pre-onset creep is rejected by the 4-day forward-level check);
   inside a gap the midpoint of the bracketing active readings is used.
7. Support check on raw readings (>= 6 before, >= 7 after onset) and a
   late-tail rule for 2-5 elevated readings at the very end.

## Verification

- House checker (`examples/reference/checker/main.ts`): **8/8 dev examples**.
- 8 synthetic cases (rise / step / spike / drift / flat / tail / few / 30000
  points): **8/8**.
- Runtime on a 30000-point case: **~0.3-0.4 s** (cap 1.2 s/case).

## Files

- `main.py` — the whole solution (~5.2 KB)
- `README.md` — this file
- `LICENSE` — MIT (kit template)
- `.makefun/freshness.json` — make.fun anchor
