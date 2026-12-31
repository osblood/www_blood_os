title: Find the page. In all of them.
line: Search for words in everything that you wrote or got: letters, books, notes. Also when you type them wrong.
shot: draw-indexer.svg
alt: Letters and pages go into an index, and a question finds the right one
tech: storage,schema
---
## The list at the end of the book

You look for "bakery" in a book of 800 pages. You do not read it all: you go to the list at the back. A search engine makes such a list for all your texts, with every word and where it stands.

## Many ways to ask

| You want | How |
|---|---|
| texts about something | some words, and the best text comes first |
| exactly this | a phrase, with the words in that order |
| what you cannot spell | *serch* finds *search* |
| what you are still typing | the first letters are enough |
| a price from 10 to 100, or a date | from and to |
| a pattern | a regular expression |

And you mix them: it must have this word, it is better with that one, and never with a third. You can say that a word in the title counts for more.

## What goes in it

You make an index and say which fields it has: a title, a text, a date, a price, some tags. Then you put things in, one by one or many at once. When one of many is wrong, none goes in, and it tells you which one.

A text that changed takes the place of the old one. So you never find a page twice.

## Words, or meaning?

This finds the words that you typed. To find a *parka* when you ask for a *warm coat*, you need [hembed](/apps/hembed/) and [hdb](/apps/hdb/). The best search uses both.

## Compared with the one in Rust

Our service in Rust stands on Tantivy, a very good search engine. For Blood we wrote an engine of our own. We sent the same questions to both, and compared **63,181 answers**. None differed, but for a short list that we know and wrote down.

```chart
title: Processor time for one search with 8 at once, in microseconds. Lower is better.
row: One frequent word | 278 | 2363
row: Three words, any of them | 1098 | 3224
row: The start of a word | 277 | 2318
row: Sorted by a number | 576 | 1999
row: A phrase of two words | 9876 | 10692
```

Measured in containers with 200,000 documents, on the same four processors, while other work ran on that machine. Two words that must both be there cost the same in both, and a word within a range costs slightly more in Blood. The app is 2.6 MB, the one in Rust 15.2 MB.

## Try it

Install it on demand from Blood Navigator Marketplace (`heroblood install indexer`), or build it from [its repo](https://github.com/osblood/blood_indexer), with `blood_lib` beside it:

```
make run            # builds hindex, and starts it
hindex --status
```

## What to know first

- **What you add is found, and safe, after a commit.** A normal stop commits too. A crash loses what was not committed, as with the Rust one.
- It starts empty. It does not read the files of the Rust one.
- It knows the forms of words in English only: *boats* finds *boat*. Other languages are searched by the word as it stands.
