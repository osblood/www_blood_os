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

## How far it is

It is being written, and it is the last large part of the heart that we port. All 199 methods have the same contract as in Rust, and we compare the answers of both on live calls. What is not there yet: the step in which it takes the place of the Rust program, with all its data. What was not tried yet: jobs on another node of the network. **Until then the Rust one keeps our own machines alive, this website included.** We have not measured its speed yet, so we say nothing about that.
