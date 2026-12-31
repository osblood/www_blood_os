title: Like Git, but peer to peer. And more efficient.
line: Your code, issues and history go straight from your Hero to that of a friend, with no GitHub in the middle. Large files are stored only once, so they take much less space than in Git.
shot: foundry-code.webp
alt: The code page of a repository in Foundry
tech: network,storage
---
## No company in the middle

Git was made to work without a centre. Then everybody put their code at one company, with the issues, the reviews and the rights. When that company is down, half the world stops.

Foundry goes back to the idea. Each Hero has the **whole** repository: code, history, issues and board. Heroes find each other over [Mycelium](/tech/network/), by their key, and bring each other up to date. No server between them, no account, no fixed address.

```drawing
draw-foundry.svg | Three Heroes that each hold the whole repository and sync with each other | Every Hero has all of it. Any of them can be off.
```

## Work on, also when you are alone

- **A change goes to the others at once**, and once a minute Foundry looks whether something was missed.
- **Messages may be lost, come twice or in another order.** What arrives is checked as a whole, and taken whole or not at all.
- **Two people changed the same?** The copies become one again, and every Hero comes to the same result by itself. What cannot be merged stays beside the file, so nothing is lost.
- **You decide who may read and who may write**, per repository.

```pictures
foundry-issues.webp | A list of issues with labels | Issues travel with the code, to every Hero that has it.
foundry-board.webp | A board with three columns | The same issues on a board. Drag them.
```

## Large files, stored once

Git keeps a photo, a video or a model again in every repository, and in every copy of it. Foundry cuts a large file into blocks, and a Hero keeps each block **once, for all its repositories together**. Change a little in a large file, and only the blocks around it are new.

```chart
title: Ten large files in five repositories, in megabytes on the disk. Lower is better.
names: Foundry | Git
row: On one Hero | 16 | 50
```

So large files need no extra server, as with Git LFS. For a long history of small text files it is the other way round today: Git packs those much tighter than we do.

## It is fast, too

| | Rust | Blood |
|---|--:|--:|
| 60 commits, one after the other | 6.0 s | 2.9 s |
| 400 lists of a folder | 1.4 s | 0.32 s |
| 400 staged writes | 1.1 s | 1.7 s |
| Memory after all of it | 124 MB | 79 MB |

Mostly faster than our Rust version, not always. Both read and write the same repositories, to the byte.

## How far it is

Two real Heroes synced both ways through their routers, also with a file that both had changed. Inviting a **person** to a repository is written, but was not tried between two people yet.
