---
name: profiling
description: Measure how time and memory grow, then attribute the cost to a named operation. Use when the user says profile, hot spots, slow, faster, scaling, "cold and warm", pastes an asv or benchmark comparison table, asks whether a change made something slower, asks whether a prototype is as fast as the incumbent, or runs out of RAM. Establishes the growth curve before profiling so the profile runs at a size where the live cost dominates. Optimizations found here ship behind the equivalence gate in preserving-behavior.
---

# Profiling

Two questions, in this order: **how does it grow**, then **where does the time go**. Reversing them is the usual mistake - a profile taken at the wrong size attributes cost to setup or to allocation instead of to the operation that dominates in the regime that matters.

## Step 1 - The growth curve, from three small sizes

Pick three sizes spanning the live range and stop: `1, 100, 1000` or `10, 100, 1000`. The goal is the **exponent**, not a headline number. A range large enough to be impressive costs minutes and settles nothing the small range did not.

- Measure **time and peak memory together**. A time-only benchmark misses the failure mode where the run dies partway.
- Measure **cold and warm separately**, so cache state cannot masquerade as an algorithmic win.
- One configuration per size. No parameter grid yet.

State the growth you found (`~linear in D`, `quadratic in group size`) and whether it matches what the algorithm should be. A mismatch between the expected and measured exponent is the finding - go no further until it is explained.

## Step 2 - Escalate only on evidence

If the curve shows no problem, report the numbers and stop. Widen the grid or reach for a profiler only when there is a measured slowdown to explain.

## Step 3 - Profile at the size the curve identified

Attribute the time to **named operations with percentages**. Usually one operation dominates and the rest is noise; say which, and say what fraction. An unattributed "it's slow in the fit" is not a result.

For a test suite, the same rule applies to repeated work: name the fixture or computation being rebuilt, and how many times.

## Step 4 - Prefer a reduction to a tuning

An algebraic reduction that avoids forming the expensive object at all subsumes every special-case optimization and is exact at every size. Look for it before tuning a loop. Cheap wins that recur: hoist a transform before a broadcast so it evaluates once per element rather than once per broadcast entry; deduplicate identical columns before an expensive per-column decomposition.

## Step 5 - Split the wins at the equivalence gate

Byte-equivalent wins ship. Wins that change the last bits get **offered**, with the measured relative drift and the measured speedup, and wait for consent. The gate itself is `preserving-behavior`.

## Step 6 - Write down what did not work

The approach that looked promising and did not pay - a JIT on the hot numpy call, a cache that lost to recomputation - is what stops the next attempt from repeating it. One line each.

## Done when

The growth exponent is established from the fewest sizes that settle it, peak memory is reported alongside time, the dominant operation is named with a percentage, and every shipped optimization is either byte-equivalent or accompanied by its measured drift. Benchmark prose states measured numbers and says what the benchmark guards - usually the scaling, not the constant.
