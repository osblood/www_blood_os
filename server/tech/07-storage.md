title: Your data in a file that you own
line: SQLite for the work of today, Foundry for the whole history. Copy a file, and you have a backup.
apps: hfoundry,hbiz
today: Your data is in a database of somebody else. You may look at it as long as you pay.
here: It is in files on your own disk, in a format that the whole world can read.
proof: 1 file | to copy, and you have a backup of a service
gives: You can leave at any time, also from us. That is why it is safe to begin.
---
## Boring on purpose

Each service keeps its rows in **SQLite**. It is on every phone in the world, it is twenty-six years old, and in fifty years somebody will still be able to read it. There is no database server to install, to watch or to update.

## And then with history

[Foundry](/apps/hfoundry/) keeps code with all its versions, issues and a board, and brings them from Hero to Hero. No company sits in the middle. Every Hero has all of it.

```pictures
foundry-code.webp | The code page of Foundry | Code, with its history.
foundry-issues.webp | Issues in Foundry | Issues, which travel with the code.
```

- **Everything is named by the hash of its content.** Change one letter, and it has another name. So nothing can change unseen.
- **A write lands whole or not at all**, also when the power goes in the middle.
- **Large files are cut into blocks**, and each block is kept once, for all repositories together.
- **Two copies can be joined** in any order, and come out the same.

Services can keep their rows in it too. Then your invoices and your projects have a history, as code has.

## What you can do with it

- **Open your data without us.** Any tool that reads SQLite can.
- **See what an invoice was in March**, and who changed it, when a service keeps its rows in Foundry.
- **Work on a train.** Both of you change things, and the two copies join later.

## We are rough with it

Our tests let 16 people write at once, and kill the server in the middle with `kill -9`. Then they count. The library in Rust opens what Blood wrote, and the other way round, and both must read the same to the byte.

## Secrets are apart

Keys and passwords are not in there. The router keeps them, encrypted, and writes down who asked for one.
