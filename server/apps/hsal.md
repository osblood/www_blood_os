title: The machine, politely asked.
line: Files, programs, network, containers and git, as calls that say exactly what goes in and what comes out.
shot: draw-sal.svg
alt: A service, an agent and a person ask hsal, which checks them and then works on the machine
tech: schema,agents
---
## No more scripts with a surprise

An app wants to unpack an archive. Usually somebody writes a line for the shell, and one day a file has a space or a `;` in its name. Then things happen that nobody asked for.

With `hsal` there is no line. An app asks for one thing, by name. Each call says who asks, and may only touch the folders that are allowed. A link that leads out of such a folder is followed first, and then refused.

What takes long does not keep you waiting. You get a number at once, and can ask how far it is, read its log, or stop it.

## Compared, answer by answer

It has the contract of our Rust service: 333 methods, and all of them are written. We sent the same requests to both. Of 1,265 cases none differed, apart from a list of differences that we know and name. Git alone was 720 of them.

```chart
title: Milliseconds for a piece of work. Lower is better.
row: List all processes | 20 | 105
row: Search in 3,000 files | 36 | 77
row: Pack 3,000 files | 68 | 69
row: Start a small program | 17 | 15
row: Hash 256 MB | 173 | 160
```

So it is not faster in everything. For most small calls you will notice nothing.

## What does not work yet

- **Some were never really run:** work on another machine, packages on anything but Ubuntu, and limits on the use of a disk, among others. The commands that they would give are tested.
- **Some ran only in containers:** making and deleting accounts, and installing packages. We did not want to try those on the machine where we made it.
- **To build a Rust repo it calls our Rust tool `lab`.** Without that on your machine, it says so.
- On a Mac, containers were not tried.
