title: It knows what you mean.
line: It turns a text into numbers, so that a computer can see that a parka is a warm coat. On your own machine.
shot: draw-embedder.svg
alt: Three texts become points on a map, and the two about coats land close together
tech: agents,storage
---
## A map of meaning

Think of a map on which each text has a place. Two texts about winter clothes lie side by side, also when they have no word in common. A tax form lies far away.

This app finds the place: a row of some hundreds of numbers, made by a small AI model. [hdb](/apps/hdb/) keeps those rows and finds what is near.

## What you can do with it

- **Search by meaning.** You ask a question in your own words, and find the page that answers it.
- **Put the best on top.** A second model reads your question beside each page that was found, and sorts them again. It is slower and more exact, so you use it for the last twenty.
- **Compare.** How much do these two texts say the same?
- **Sort into boxes.** Is this letter a complaint, a question or an order?
- **Make heaps.** A thousand answers, put together by subject. And throw out what is there twice.
- **Pull out names and words.** Who and what is in this text, and which words matter most.
- **See the language** of a text.

## In your language

The model that it uses by default is the smallest and the fastest, and knows many languages. There are others: some for English only, one for 70 languages, and one for long texts.

## Nobody reads along

The models run on your own machine. The app keeps nothing of what you send: a text comes in, numbers go out.

Apps that were made for the embeddings of OpenAI can use it as it is, because it answers in the same form. [hproxy](/apps/hproxy/) gives it an address on the web, when you want that.

## What an agent does with it

An agent cannot read all that you have for each question. So it first looks for the ten pages that matter, and reads those. How good the answer is depends on that search.

## From the command line

```
hembed embed "a small boat"      # the row of numbers
hembed similarity "a dog" "een hond"
hembed rank "how do I pay?" "By card or cash." "We open at nine."
hembed language "Goedemorgen allemaal"
```

## Compared with the one in Rust

The Rust one needs ONNX Runtime, a library that you have to install. This is one app of 2.5 MB with an engine of our own. It reads the same model files.

```chart
title: Calls in a second. Higher is better.
row: A question, 1 caller | 677 | 439
row: A question, 8 callers | 1606 | 500
row: A question, 32 callers | 1814 | 482
```

Measured in containers on a Ryzen 7 7700, while other work ran on that machine, which hurts the Rust one more. The arithmetic itself is about as fast in both. The gain is in how the work is cut.

Most models give the same numbers as in Rust, so what you stored with one can be searched with the other. The model for 70 languages is the exception: what the Rust one stored with it is best made again.

## Try it

Install it on demand from Blood Navigator Marketplace (`heroblood install embedder`), or build it from [its repo](https://github.com/osblood/blood_embedder), with `blood_lib` beside it, and `make run` starts it.

## What to know first

- **On Linux it needs a processor with AVX2.** Most from Intel and AMD of the last ten years have that. There is a download for a Mac with Apple Silicon too, but we measured it on Linux only.
- The first start brings the models, about 3 GB.
- With all ten models in use it takes some 3 GB of memory. A model that nobody uses for five minutes goes out again.
