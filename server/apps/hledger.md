title: A book that nobody can change afterwards.
line: A blockchain for a group that knows its members. Several Heroes keep the same book, and agree on every line before it is written. Research, and a prototype that works.
shot: draw-ledger.svg
alt: A call goes to a few writers drawn by lot, who agree on its place, and then every Hero has the same rows
tech: storage,schema
---
## Who keeps the book?

Some things belong to several people at once. Who owns this name? Who paid whom? Which machines belong to us? Normally one of you keeps that list, or a company does, and the others have to trust it.

With a ledger **everybody has the whole book**, and a line is only written when most of them agree. Nobody can change what stands in it, also not the one who wrote it.

## Is it a blockchain?

**Yes, one with known members.** It has blocks that are tied to each other, votes, signed calls, and contracts. Nobody can spend twice, and no single party is in charge. It has no mining, no coin of its own and no price for a call. Strangers cannot join, and that is on purpose: because you know who takes part, all of that can stay out.

## A few write, and they change

When everybody writes, it is slow. When one writes, you have to trust that one. So a few are **drawn by lot**, at most about thirty, and after a while others get their turn. The rest follow and check.

It goes on as long as more than two thirds of the writers work and are honest.

## An app, like any other

What others call a smart contract is here an ordinary app with a [schema](/tech/schema/). You write what your rows are and what the methods do. You write nothing about keys, blocks or the network. And who calls your app does not notice that there is a ledger below it.

Four commands bring you from an empty folder to a vote that runs on four nodes:

```bash
blood_ledger/scripts/new_app.sh my_vote vote
cd my_vote
make test       # its rules, without a ledger
make up         # four nodes on this machine
make try        # your app on them
```

Three examples come with it: money, a register of names on the internet, and the lists of a group.

## Also safe for later

One day a quantum computer may break the signatures that the world uses now. So each call is signed twice, in the way of today and in one that is made to hold then. Both must be good. Over a long distance that costs 6% more time.

## What we measured

| | |
|---|---|
| **11,236** signed calls a second | four nodes. Each call is final after a tenth of a second |
| **1,880** a second | twenty nodes, all on one machine, so each had a twentieth of it |
| **0.46 seconds** until it is final | twenty nodes in five parts of the world. The distance was made on one machine |
| **0** lost, **0** done twice | while we killed each copy of an app twice, and put a new version in its place |

## We also tried to steal

Spend the same money twice at two nodes, at the same moment. Change the amount on the way. Say "I am the administrator". Use an old call once more. Each of these is a test, and each is refused. All that a bad node can do is not pass on your call, and then you go to the next one.

## How far it is

**This is research. Put nothing of value on it.** Nobody from outside has looked at it.

- The list of members is fixed at the start. Nobody can join or leave yet.
- One call that makes an app crash makes it crash at every node. That has to be solved before any real use.
- Everybody with a copy can read all that is in it. That is how it is meant: put no secrets in it.
- For the Mac it is built, and not tried there yet. All our tests ran on Linux.
- Strangers cannot join, and it has no coin of its own. It is for groups who know each other.
