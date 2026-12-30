title: Your data in a file that you own
line: SQLite for the work of today, Foundry for the whole history. Copy a file, and you have a backup.
apps: hfoundry,hbiz
---
## Boring on purpose

Each service keeps its rows in **SQLite**. It is on every phone in the world, it is twenty-six years old, and in fifty years somebody will still be able to read it. There is no database server to install, to watch or to update.

## And then with history

[Foundry](/programs/hfoundry/) is a repository with all its versions, in one SQLite file. Think of Git, with issues and a board, but as one file.

```pictures
foundry-code.webp | The code page of Foundry | Code, with its history.
foundry-issues.webp | Issues in Foundry | Issues, in the same file.
```

- **Everything is named by the hash of its content.** Change one letter, and it has another name. So nothing can change unseen.
- **A write lands whole or not at all**, also when the power goes in the middle.
- **Large files are cut into blocks**, and each block is kept once, for all repositories together.
- **Two copies can be joined** in any order, and come out the same.

Services can keep their rows in it too. Then your invoices and your projects have a history, as code has.

## We are rough with it

Our tests let 16 people write at once, and kill the server in the middle with `kill -9`. Then they count. The library in Rust opens what Blood wrote, and the other way round, and both must read the same to the byte.

## Secrets are apart

Keys and passwords are not in there. The router keeps them, encrypted, and writes down who asked for one.
