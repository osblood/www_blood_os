title: A small language that cannot do harm.
line: Let somebody else write a few lines for your app. They can count, choose and repeat, and touch nothing that you did not give them.
shot: draw-script.svg
alt: A script goes into the engine, which counts its steps and its memory, and reaches only the functions that the app gave it
tech: one-binary,agents
---
## When a setting is not enough

Your shop gives a discount. Then somebody asks: only on Tuesdays, only above fifty euro, and not for books. You can build a screen with forty boxes to tick. Or you let them write it down:

```
fn price(order) {
    if order.day == "Tuesday" && order.total > 50 && order.kind != "book" {
        order.total * 90 / 100
    } else {
        order.total
    }
}
```

But then a stranger's code runs inside your app. That is what this is for.

## It starts with nothing

A script cannot open a file, reach the network or start a program. Not because we forbid it: **the words for it do not exist.** Your app adds the functions that it wants to give, one by one, and the script has those.

It also cannot hang your app, or eat its memory. You say how many steps and how much memory it gets. When that is used up, the script stops, and your app goes on.

## A complete language all the same

Lists, maps, functions that take functions, texts in every alphabet, dates, JSON and search patterns. When something is wrong, it says where, and what you probably meant.

```bash
bloodscript -e 'print([1, 2, 3].map({ x => x * 2 }))'
bloodscript order.bs monday     # a file, with a word for it
bloodscript                     # type, and see the answer
```

You can use it in two ways: as a library inside an app in Blood, or as a command on its own. There it can read more, since then it is your own script.

## Is it fast?

It is for rules and small jobs, not for heavy work. Beside Lua, also written in Blood, it is faster at building and reading long lists. At a plain loop of twenty thousand rounds it needs two and a half times as long.

## How far it is

Version 0.6.0. It has a tutorial, a description of the whole language, and 35 example scripts of which the answers were also computed in Python. Every example in its texts is run by the tests.

It is made for Blood 0.0.25, and still has to move to the version that our other apps use. So none of our apps has it inside yet.
