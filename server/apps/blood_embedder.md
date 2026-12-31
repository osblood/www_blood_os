title: It knows what you mean.
line: It turns a text into numbers, so that a computer can see that a parka is a warm coat. On your own machine.
shot: draw-embedder.svg
alt: Three texts become points on a map, and the two about coats land close together
tech: agents,storage
---
## This one is being written

There is no program yet. This page tells what it will do. It follows our service in Rust, `hero_provider_embedder`, which works today. So what stands here is what that one can do.

## A map of meaning

Think of a map on which each text has a place. Two texts about winter clothes lie side by side, also when they have no word in common. A tax form lies far away.

This program finds the place: a row of some hundreds of numbers, made by a small AI model. [hdb](/programs/hdb/) keeps those rows and finds what is near.

## What you can do with it

- **Search by meaning.** You ask a question in your own words, and find the page that answers it.
- **Put the best on top.** A second model reads your question beside each page that was found, and sorts them again. It is slower and more exact, so you use it for the last twenty.
- **Compare.** How much do these two texts say the same?
- **Sort into boxes.** Is this letter a complaint, a question or an order?
- **Make heaps.** A thousand answers, put together by subject. And throw out what is there twice.
- **Pull out names and words.** Who and what is in this text, and which words matter most.
- **See the language** of a text.

## In your language

The model that the Rust one uses by default knows more than 100 languages. There are others: small and fast ones for English, and a larger one for 70 languages and more.

## Nobody reads along

The models run on your own machine. The program keeps nothing of what you send: a text comes in, numbers go out.

Programs that were made for the embeddings of OpenAI can use the Rust one as it is, because it answers in the same form.

## What an agent does with it

An agent cannot read all that you have for each question. So it first looks for the ten pages that matter, and reads those. How good the answer is depends on that search.
