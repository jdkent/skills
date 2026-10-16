---
name: profiling
description: Profiling how time and memory grow, attributing the cost to a named operation, and proving each optimization with before/after numbers. Use when the user says profile, slow, faster, speed up, efficient, parallelize, benchmark, out of memory or ran out of RAM, wants to save memory (a smaller dtype, sparse data), asks how large an input can get on a machine, pastes an asv or benchmark table, or asks whether a change is slower or faster than main. Optimizations ship through the equivalence gate in preserving-behavior.
---

# Profiling

Two questions, in order: **how does it grow**, then **where does the time go**. A profile taken at the wrong size blames setup or allocation instead of the operation that dominates where it matters.

## Step 1 - Pin the baseline input

Measure on the real call pattern and a production-shaped input: the query parameters the frontend sends, a real record of realistic size, a restored dump, uncached unless the cache is the question. Say which input it is. Long or memory-heavy runs go to beast, not the laptop, and on an otherwise idle machine so the numbers are clean.

## Step 2 - The growth curve, from three small sizes

Three sizes spanning the live range (`10, 100, 1000`). The goal is the **exponent**, not a headline number.

- Measure **time and peak memory together**; a time-only benchmark misses the run that dies partway.
- Measure **cold and warm separately**, so cache state cannot pass for an algorithmic win.
- One configuration per size; no parameter grid yet.

State the growth (`~linear in D`, `quadratic in group size`) and whether it matches what the algorithm should do. A mismatch is the finding; go no further until it is explained. If the curve shows no problem, report the numbers and stop.

## Step 3 - Profile at the size the curve identified

Attribute time to **named operations with percentages**. Usually one dominates; say which and what fraction. For a test suite, name the fixture or computation rebuilt and how many times.

## Step 4 - Prefer a reduction to a tuning

An algebraic reduction that avoids forming the expensive object subsumes special-case optimizations and is exact at every size. Look for it before tuning a loop: hoist a transform before a broadcast, deduplicate identical columns before a per-column decomposition, keep data sparse or in a smaller dtype end to end.

**Parallelism**: check the hot path can use it before adding workers. Equal times at 1 and 8 threads means GIL-bound: use processes or vectorize. Count memory per worker against the machine before choosing a worker count.

## Step 5 - Before/after, through the gate

Benchmark before and after on the step 1 input. Byte-equivalent wins ship; wins that change the last bits are **offered** with the measured drift and speedup and wait for consent. The gate is `preserving-behavior`. A change that does not measurably help is reverted.

## Step 6 - Write down what did not work

One line each: the JIT that did not pay, the cache that lost to recomputation.

## Done when

The baseline input is named, the growth exponent is established from the fewest sizes that settle it, peak memory is reported beside time, the dominant operation is named with a percentage, and every shipped optimization has before/after numbers and is byte-equivalent or carries its measured drift.
