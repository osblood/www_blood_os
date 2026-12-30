title: A repository with its whole history in one file.
line: Code, issues, a board and all versions. Copy the file, and you have copied everything.
shot: foundry-code.webp
alt: The code page of a repository in Foundry
tech: storage,schema
---
## Git, but a file

A repository in Foundry is one SQLite file. No folder with ten thousand small ones. You back it up by copying it. You can look into it with tools that exist for twenty years.

Everything in it is named by the hash of its content, so nothing can change without being seen. Each write lands whole or not at all.

```pictures
foundry-issues.webp | A list of issues with labels | Issues, with labels, milestones and people.
foundry-board.webp | A board with three columns | The same issues on a board. Drag them.
```

## Rust and Blood on the same file

The Rust program and the Blood program open each other's repositories. Our test lets each make one and change the other's, and then compares what they read, to the byte. It does that also with a file of 421 MB and 2,000 commits.

## Large files without pain

A video of 2 GB does not belong in Git. Here it is cut into blocks, and each block is kept once. Change a little, and only a little is stored.

## Beside Rust

| | Rust | Blood |
|---|--:|--:|
| 60 commits, one after the other | 6.0 s | 2.9 s |
| 400 lists of a folder | 1.4 s | 0.32 s |
| 400 staged writes | 1.1 s | 1.7 s |
| Memory after all of it | 124 MB | 79 MB |

Mostly faster, not always. All services of Blood OS can keep their data in it too, so your projects and invoices also have a history.
