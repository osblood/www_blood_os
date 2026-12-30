title: Is Rust still slower when we build it for speed?
line: We gave our Rust service its best chance and put it beside Blood again, on a very busy machine. The gap got smaller, and Rust won some.
date: 30 December 2026
by: The OurWorld open-source team
---
In our earlier tests, Blood beat our Rust programs on most work. There was a catch, and we said so: our Rust programs are built to be **small**, not fast. So we built one for speed and measured again.

In short: built for speed, the Rust service needs about half the processor time for much of its work. Blood still needs less for lists and for running flows. For the smallest calls and for searching the log, Rust needs less.

## What we tested

The service is `hero_reflex`. It keeps flows, checks them for mistakes and runs them. A flow is a small program of steps, such as "ask this service, then add it up". We have this service in Rust and in Blood. Both take the same calls.

We compared four programs, all release builds:

- **Rust, small:** as we build it today, with `opt-level = "z"`.
- **Rust, native:** the same, with `target-cpu=native`. The compiler may then use everything this processor can do.
- **Rust, fast:** native, and `opt-level = 3`, which asks for speed instead of a small program.
- **Blood:** the normal release build.

## How the test works

Each program runs in a container of its own that is a complete small Hero, with its own router and process manager, and 100 flows stored. All four get the same questions through that router, and the service has the same four of the 16 processors in each.

The questions are the daily work of the service:

- **Small calls:** a ping, or writing one line in the log.
- **Reading:** one flow of 60 steps, a list of 100 flows, or 50 lines from the log.
- **Checking and storing:** look for mistakes in a flow of 60 steps, or store a small one.
- **Running:** a flow with four sums, one with 20 calls in a row, and one with 50 rounds, 8 at a time.

A small program sends the next question as soon as an answer is in, for one second, and looks at every answer. Only one of the four is asked at a time. We go down the list and then back up, so each gets two turns, and nobody always has the best moment. The numbers are the average of the two.

## The machine was very busy

This was not a quiet laboratory. It is the machine we work on, and others were compiling and testing at the same time. When we started, about 105 tasks wanted a processor, and there are 16. At the end it was 66.

That has two effects:

- **Answers per second are of little use here.** A program that has to wait for its turn looks slow. Earlier that day the same ping gave about 6,000 answers per second. In this test it was between 570 and 760, for all four.
- **Processor time is the better measure.** It counts only the time in which the service really works, not the time it waits. It is not perfect: on a crowded machine the programs also push each other's data out of the fast memory of the processor.

So we show processor time, and we see a difference of 10 or 20 percent as no difference at all.

## The results

Processor time for one answer, in milliseconds. Lower is better.

| What | Rust, small | Rust, native | Rust, fast | Blood |
|---|---|---|---|---|
| ping, 32 callers | 0.11 | 0.12 | **0.09** | 0.14 |
| write a log line | 0.18 | 1.78 | **0.13** | 0.23 |
| find 50 log lines | 3.19 | **1.87** | 2.31 | 4.96 |
| read a flow | 1.73 | 1.61 | 0.74 | **0.64** |
| list 100 flows | 8.71 | 7.00 | 2.44 | **1.54** |
| check a flow | 35.98 | 36.08 | 17.17 | **12.98** |
| store a flow | 7.21 | 6.73 | 2.67 | **2.18** |
| run four sums | 30.97 | 23.14 | 14.91 | **12.59** |
| run 20 calls | 96.04 | 121.25 | 76.67 | **38.27** |
| run 50 rounds | 354.17 | 322.50 | 230.00 | **69.65** |

The 1.78 does not fit the rest. We think it was one bad moment on a busy machine.

**Native alone did little.** Some numbers went down a bit, others up. This service mostly handles text and stored data, and has little use for the special instructions of a processor.

**Building for speed did a lot.** Listing flows took less than a third of the processor time, checking them about half.

This is what is left between the fast Rust and Blood:

```chart
title: Running a flow: processor time in microseconds, with Rust built for speed. Lower is better.
row: four sums | 12590 | 14910
row: 20 calls in a row | 38270 | 76670
row: 50 rounds | 69650 | 230000
```

```chart
title: Other work: processor time in microseconds, with Rust built for speed. Lower is better.
row: read a flow | 640 | 740
row: list 100 flows | 1540 | 2440
row: check a flow | 12980 | 17170
row: store a flow | 2180 | 2670
row: find 50 log lines | 4960 | 2310
```

## Memory and size

```chart
title: Highest memory during the test, in MB, with Rust built for speed. Lower is better.
row: hero_reflex | 92 | 274
```

The Blood program is 23 MB. The Rust one is 110 MB, and 88 MB when built for speed. That the fast one is also the smaller one surprised us, and we do not know why yet.

None of the four gave a wrong answer.

## Where Blood did worse

**Searching the log took Blood twice as much processor time as the fast Rust.** In quieter tests that same day Blood was the faster one here, against the small Rust. We do not know yet what made the difference.

**For the smallest calls Rust needs less too.** There is hardly any work in a ping, so this is the cost of taking a call and giving an answer. For Rust, that cost is lower.

## What this does not tell you

- It does not say which language is faster. These are two programs of ours, and the Blood one was written later, by people who knew the first one.
- Two turns of one second is a short test. With this much other work, we would want to repeat it on a quiet machine before we trust the small differences.
- We did not test `opt-level = 3` without `native`, so we cannot say how much each of the two gave.
- The small Rust build was some hours older than the other two, with slightly different code.

## What we learned

Look at how a program is built before you compare languages. A large part of what looked like "Blood is faster" was "our Rust was built to be small".

The [full numbers](https://forge.ourworld.tf/blood_code/blood_reflex/src/branch/development/docs/speed_fast_rust.md) are in the repo, and so is the [program that measures](https://forge.ourworld.tf/blood_code/blood_reflex/src/branch/development/compatibility_test/speed.py).
