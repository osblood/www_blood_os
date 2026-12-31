title: Find the page. In all of them.
line: Search for words in everything that you wrote or got: letters, books, notes. Also when you type them wrong.
shot: draw-indexer.svg
alt: Letters and pages go into an index, and a question finds the right one
tech: storage,schema
---
## This one is being written

There is no program yet. This page tells what it will do. It gets the contract of our service in Rust, `hero_indexer`, which works today. So what stands here is what that one can do.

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

This finds the words that you typed. To find a *parka* when you ask for a *warm coat*, you need [blood_embedder](/programs/blood_embedder/) and [hdb](/programs/hdb/). The best search uses both.
