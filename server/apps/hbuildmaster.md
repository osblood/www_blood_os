title: It builds everything, on another machine.
line: Ask for a build, follow its log, and try the result in a container that nobody used before.
shot: builds-list.webp
alt: A list of builds of our own repositories, some of them failed
tech: one-binary,storage
---
## A real afternoon

The picture shows our own builds of 30 December 2026. Some are red. That is what it is for.

A build runs in a new container, as a user without rights and without a token. The master sends it to the machine with the most room. When the master stops in the middle, nothing is lost: it follows the build again when it is back.

```bash
hbuildmaster build blood_code/blood_publisher --wait
hbuildmaster try <build> '/build/hpub --info'
```

## And then you can have it

Each change of our apps is built by itself within minutes, for Linux and for the Mac. When that goes well, the new app is on [builds.twin.tf](https://builds.twin.tf/latest/development/) for everybody. All that you install from this site comes from there.

## Does it also work somewhere else?

`try` answers that. It puts the files in a fresh container, runs your command, and throws the container away. "It works on my machine" is not enough for us.

## Why builds feel different now

```chart
title: Our router, a full release build, in seconds. Lower is better.
row: From nothing | 34 | 585
```

The Rust router also has more code in it, about 85,000 lines against 35,000. Even so: after a change of one line, Blood needs 9 seconds. You stay in your thoughts.
