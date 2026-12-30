title: Your computer should work for you
line: Why we built Hero OS, why we wrote parts of it again in Blood, and why we give it away.
---
## Where is your life?

Your mail is at one company. Your documents at a second, your plans at a third, your chats at a fourth. Each has a login, a price and a page with new rules. None of them talks to the others, unless you pay a fifth.

And now an AI should help you with all of it. So it gets a key to everything, at a sixth company.

**We think that this is upside down.** Your data should be with you. Programs should come to the data, and so should the AI.

## A Hero

A Hero is one computer, or one account on it, that works for one person or one team. It can be a box in your home or a server that you rent. On it are the services that you need: projects, mail, documents, code, the books of your company, and agents that help.

- **They are yours.** They run without a cloud account, and your data is in files that you can copy.
- **They know each other.** One heart, one way to call, one list of what can be done.
- **People and agents use the same door.** An agent can do what you allow, and nothing else.
- **Heroes find each other.** Your calendar asks the calendar of a friend, without a company in the middle.

```drawing
draw-map.svg | The parts of Blood OS | Everything goes through one heart, and everything has a schema.
```

## Why did we not take what was there?

We tried. There are good programs for each of these things. But each brings its own login, its own database, its own web server and its own idea of what a user is. After ten of them you are a system administrator.

We wanted **one idea, all the way down**: describe a service once, and get its storage, its client, its documentation, its screens and its tools for agents. That did not exist. So we made it, for more than a year, in Rust.

## Then came Blood

On a day in December we read about [Blood](https://blood-lang.org). A function says in its first line what it may touch: files, the network, the clock. When it can fail, the type says how. A program that waits for others stays simple to read. And it compiles in seconds.

We were in love on day one.

So we asked a question that we could test: **can we take a service out, put one in Blood in its place, and nobody notices?** On 28 December 2026 we made the first commits. Two days later a Blood program did the flows of one of our own machines.

## Why in the open?

Because you should not trust a computer that you cannot look into. Because we use the work of others every day: Blood and blood-web by Anomaly, PoraUI by Porabuild, Linux, SQLite and Mycelium. And because it is more fun.

All of it is under Apache 2.0. Take one library, one program, or only an idea.

## Is it ready?

No. It is early, parts are missing, and we say so on [each page](/programs/). But it runs, we measure it, and we show you also [where it loses](/results/).

If you ever thought that a computer could be **on your side**, come and [build with us](/community/).
