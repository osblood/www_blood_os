title: Sixteen minutes of everything at once
line: 24 callers without a pause, on hero_reflex in Rust and in Blood. Blood answered more, and used more disk.
date: 30 December 2026
by: The OurWorld open-source team
---
A quick test says little about a service that has to run for months. So we gave `hero_reflex`, the service that checks and runs flows, sixteen minutes of hard work: 24 callers who run, read, check and store flows and write the log, all at once.

Rust and Blood ran at the same time, on the same processors, each in a Hero of its own.

```chart
title: Requests answered in 16 minutes. Higher is better.
row: all requests | 565974 | 396533
```

```chart
title: Runs finished in 16 minutes. Higher is better.
row: runs of flows | 6745 | 1414
```

Neither of these two gave a wrong answer or lost one. The Rust numbers are of the glibc build, the faster of the two that we tried; the other one, which we publish, had 4 wrong or missing answers.

## Memory

```chart
title: Memory after the last round, in MB. Lower is better.
row: after 16 minutes | 316 | 2100
```

Both still grew at the end: Blood by 49 MB in the last quarter, Rust by 611 MB. We want that to be zero, and it is not yet.

## Where Blood did worse

```chart
title: Disk at the end, in MB. Lower is better.
row: after 16 minutes | 463 | 97
```

Part of that is because Blood finished almost five times as many runs, and each one is stored. For each finished run it is 66 KB against 56 KB, so Blood still takes a little more.

**Too many callers at once is still a weak spot.** After the sixteen minutes we sent small calls from 128 callers together. Here Rust wins, and by a lot:

```chart
title: Small calls per second with 128 callers, after the long test. Higher is better.
row: ping | 642 | 5283
```

No call got a wrong answer. We have not found out yet why Blood is so much slower here.

**Both also became slower as the stored data grew.** Blood checked 10 flows a second at the start, and 4.5 at the end.

## Why it matters to us

Since 30 December 2026 the Blood program does this work on one of our own machines, in place of the Rust one, on the same files. The Rust program is still there, one command away.

The [full report](https://forge.ourworld.tf/blood_code/blood_reflex/src/branch/development/docs/stability.md) has every number.
