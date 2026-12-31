title: One place to remember everything.
line: Values, lists, who belongs to whom, and what looks alike. Four kinds of memory in one small app.
shot: draw-db.svg
alt: Services, agents and apps that know Redis ask hdb, which holds keys, a graph, an ontology and vectors
tech: storage,router
---
## Every app has to remember

Who is logged in. What still has to be done. Which customer belongs to which company. Which photo looks like this one. Usually that takes three or four databases, each with its own server and its own trouble. `hdb` does it with one, in an app of 3.6 MB.

You can talk to it from the command line. All that you see below was typed, and works.

## 1. Values, and lists of them

The simplest memory: a name and what belongs to it.

```bash
hdb SET greeting hello
hdb GET greeting                      # "hello"
hdb SET code 4711 EX 600              # forget it after ten minutes
hdb INCR visitors                     # one more. Never counts double
```

Not only text. It has six kinds:

| Kind | Good for |
|---|---|
| **Text and numbers** | a setting, a counter, a code that expires |
| **Hash**: fields with a value | a person with a city and a phone |
| **List**: in order | work to do: put in at one end, take out at the other |
| **Set**: each thing once | who was here, and who was in both rooms |
| **Sorted set**: each with a score | the ten best, or what comes first |
| **Stream**: what happened, in order | events, read by several workers, and each knows what it had |

## 2. A graph: who belongs to whom

Things, and lines between them. Ann works at a bakery, and the bakery is in Ghent.

```bash
hdb GRAPH.NODE.ADD person name Ann          # 1
hdb GRAPH.NODE.ADD company name Bakery      # 2
hdb GRAPH.NODE.ADD city name Ghent          # 3
hdb GRAPH.EDGE.ADD works_at 1 2
hdb GRAPH.EDGE.ADD in 2 3
hdb GRAPH.PATH 1 3                          # from Ann to Ghent, over the bakery
```

It finds things by their kind and what is true of them, shows the neighbours, walks several steps, and finds the shortest way between two.

## 3. An ontology: the rules of that graph

When many apps and agents write in one graph, it becomes a mess. One writes `works_at`, the other `employer`. An ontology says which kinds and which lines there are.

There are ten in it: business, technology, commercial, people, news, legal, financial, product, health and education. Or you bring your own. Make it strict, and it refuses what is not in there:

```bash
hdb GRAPH.ONTOLOGY.LOADDEFAULT business
hdb GRAPH.ONTOLOGY.USE business
hdb GRAPH.ONTOLOGY.STRICT ON
hdb GRAPH.EDGE.ADD banana 1 2    # refused, and it says what is allowed
```

For an agent that is a real help: the answer tells it what to do better.

## 4. Vectors: what looks alike

An AI model can turn a text or a photo into a row of numbers. Things that mean the same get numbers that are close. `hdb` keeps those rows, and finds the nearest.

```bash
hdb VECTOR.CREATE shop 3
hdb VECTOR.ADD shop 1 "[0.9,0.1,0]"
hdb VECTOR.ADD shop 2 "[0,0.2,0.9]"
hdb VECTOR.BUILD shop
hdb VECTOR.SEARCH shop "[1,0.2,0]" 1        # number 1 is the nearest
```

That is how a search for "warm coat" can find a parka. **The numbers have to come from a model.** `hdb` keeps and compares them, and does not make them. That is the work of [hembed](/apps/hembed/). In our test with 10,000 rows it found 99.9% of the ten nearest.

To search for the words themselves is another trade. For that there is [hindex](/apps/hindex/).

## Three ways in

- **Our services** call it straight, over a socket.
- **Agents and other apps** go through the [router](/apps/hrouter/), which knows who asks.
- **Apps that know Redis** can stay as they are: `hdb --redis` speaks their language, for the commands that it has.

There is room for 1,000 databases beside each other, so apps do not get in each other's way.

## Compared with the one in Rust

We sent the same requests to both and compared **41,167 answers**. None differed, but for a short list that we made different on purpose.

```chart
title: Processor time for one call with 32 at once, in microseconds. Lower is better.
row: Read a value | 27 | 108
row: Write a value | 32 | 128
row: Read from a hash | 25 | 183
row: Neighbours in a graph | 99 | 1128
```

```chart
title: From start to the first answer, with data in it, in milliseconds. Lower is better.
row: Start | 75 | 1526
```

Measured on 30 December 2026 in containers on the same four processors, while other work ran on that machine. So look at the large differences, and not at the small ones.

With an app that speaks Redis the gain is smaller: between 1.1 and 2.9 times as many calls in a second with 32 connections, and for some calls the slowest answers take longer than with Rust. Right after it is filled, it also holds more memory: 170 MB against 121.

## Try it

Install it on demand from Blood Navigator Marketplace (`heroblood install db`), or build it from [its repo](https://github.com/osblood/blood_db), with `blood_lib` beside it.

## What to know first

- **When the machine itself goes down, the last writes can be lost.** It puts them on the disk in groups of about a hundred, or ten times in a second. The Rust one does the same.
- **The Redis door has no password.** Whoever reaches it can read and change all. It listens on your own machine only, unless you say otherwise.
- **Not all of Redis is there:** no publish and subscribe, no `MULTI`, no scripts.
- The files are not encrypted, and there is no window for it.
- To pick places from the middle of a very long sorted set is slow, here and in Rust.
