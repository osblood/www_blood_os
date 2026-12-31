title: It keeps everything alive.
line: Services that start again when they fall, jobs that wait for each other, and one place for all logs.
shot: proc-overview.webp
alt: The overview of hproc with eight running services, one run and one failed job
tech: one-binary,router
---
## Nobody should have to watch a machine

Your mail, your planner and your website are programs. Somebody has to start them in the right order, start them again when they fall, and remember what they said. On a Hero that is `hproc`.

```pictures
proc-services.webp | Nine services, eight running and one stopped | Services: what runs, for how long, and what was started again.
proc-map.webp | Boxes with arrows from sensors to a screen in the kitchen | What needs what. The screen in the kitchen starts last.
```

## Three kinds of work

- **A service** stays up. It can wait for others, and be checked: does its port answer, does its page, does its socket?
- **A job** ends. You see how long it took, what it used, and with which number it ended.
- **A run** is a set of jobs that wait for each other. What can go at the same time does.

And a **schedule** starts a job at half past six, on Fridays, or once a year when the tomatoes must be sown.

```pictures
proc-jobs.webp | A list of jobs, one of them failed | One job failed. It is red here, and stays until somebody looked.
proc-schedules.webp | Four schedules with their next time | Schedules, in words and with the next time.
```

## All logs in one place

Every line of every program, live. Pick one service, only the errors, or the last quarter of an hour.

```pictures
proc-logs.webp | Lines of several programs under each other | The garden, the photos and the choir, as they happen.
```

## Also on another machine

A job can run over SSH on another computer, copy files there and back, or hold a tunnel open. A terminal in it keeps running when your window closes, and you come back to it later.

## Beside the one in Rust

Both did the same work in turn, on the same four processors, with 30 services each.

```chart
title: Requests per second, 8 callers. Higher is better.
row: find 100 log lines | 12015 | 876
row: list 100 jobs | 702 | 345
row: state of 30 services | 574 | 303
row: read one job | 3302 | 7894
```

```chart
title: Jobs per second, from start to end. Higher is better.
row: 16 at once | 697 | 170
row: one at a time | 238 | 167
```

The program is 12 MB, against 51 in Rust. **But it uses more memory: 52 MB a minute after all this work, against 24.** And as the chart shows, reading one job is slower.

One job at a time is about the same in both: half an hour earlier Rust did 242 in a second. The Rust program is built to be small; built for speed it would be quicker. [All numbers](https://forge.ourworld.tf/blood_code/blood_proc/src/branch/development/docs/blood_proc_manual/12_speed.md).

## How far it is

We gave the same work to both programs in more than 400 cases, and put the answers side by side. They were the same, but for [three small differences that we know](https://forge.ourworld.tf/blood_code/blood_proc/src/branch/development/docs/blood_proc_manual/11_comparison.md).

**On both our machines it now does the work.** It took the place of the Rust program on the first on 30 December 2026, and on the second a day later, the one with the proxy and the way in to this website. All services ran on. The Rust program and a copy of its data are kept, for when we have to go back.

It is young: it has done this for hours, and the one in Rust did it for much longer.

Know this before you give it a key for SSH: private keys are not encrypted on the disk. The [page about security](https://forge.ourworld.tf/blood_code/blood_proc/src/branch/development/docs/blood_proc_manual/09_security.md) says what to do.
