title: The machine that does the building.
line: Give it a repository, and you get apps back, or a clear answer why not.
shot: builder-build.webp
alt: A build that took 38 seconds, with the file that came out of it and its log
tech: one-binary,storage
---
## Somebody has to do the work

[The build master](/apps/hbuildmaster/) takes the requests and keeps the lists. `hbuilder` is who does it: it fetches the repository, builds it, runs the tests, and keeps what came out. You can have one, or ten on ten machines.

It also works without a master. Ask it yourself, from its window or with one call.

## How far should it go?

| Level | It says |
|---|---|
| **build** | does it make an app? |
| **lint** | is it written well? |
| **test** | do its own tests pass? |
| **end to end**, **integration** | does it also work beside the others? |

It stops at the first that fails, and shows the lines of the log that matter.

## Code of others, in a closed box

To build something is to run it. A repository in Blood is built in a container that sees its own files, its log, and nothing else of the machine. It runs as a user without rights, with a limit on memory and processor.

**A repository in Rust is built as the user of the Hero itself.** Use a machine for that which does nothing else.

## Try what is not finished

You do not have to commit first. It can take the folder as it is on your laptop, also with a changed library beside it, and build that. Only what changed travels.

What it makes from a real commit is kept under the hash of the file. So later you can always say: this app came from that code.

## On a Mac too

On a Mac it can stand alone: one file, with its own key and its own place in [our network](/tech/network/). It needs no other app of ours. Only the build masters on its list can reach it, and for anybody else it is as if nothing were there. It installs by itself almost all that a build needs.

## How far it is

It takes the same calls as the builder in Rust, and has been building our own repositories since the last days of 2026: in the first hours of the new year about thirty of them. Four machines with Linux and one Mac do that now. The other machines of our farm still run the one in Rust.

Builds for Linux on ARM are written, but not tried on real repositories.
