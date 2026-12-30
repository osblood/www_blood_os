title: You talk. It writes. Nobody listens in.
line: Speech to text on your own computer, in ten languages. No sound and no text leaves the machine, and it needs no internet.
shot: voice-window.webp
alt: The window of Blood Voice with a Dutch text in three paragraphs
tech: windows,one-binary
---
## Your voice stays at home

Most programs that write down speech send it to a company. Your doctor's letter, your meeting, your bad mood on a Monday. `hvoice` does the work on the processor of your own machine. You can pull out the network cable, and it goes on.

Six and a half minutes of Dutch take it 4.5 seconds on a fast Mac.

## What it can do

- **Write while you speak**, on a Mac, or write out a recording.
- **Make paragraphs**, by itself.
- **Spell names right.** Give it a list, such as Incubaid and Mycelium, and it gets them right more often.
- **Stay in your language.** You choose it, and it does not wander. Finding it out by itself is there when you ask for it.

English, Dutch, Spanish, Italian and Portuguese in the window. Swedish, Danish, Norwegian, Icelandic and Afrikaans on the command line.

```bash
hvoice                                             # the window
hvoice --file talk.wav --lang nl --paragraphs --names "Incubaid, Mycelium"
```

## All of the recognizer is Blood

No C, and no library for machine learning. It is a port of [tinyasr](https://github.com/dkaraush/tinyasr) in Rust, with the same models, and it makes the same number of mistakes: 11.1% of the words, over ten languages.

It took some tuning to get there. [The whole story, with all numbers](/blog/voice/) is on the blog, also where tinyasr is still faster.

## What does not work yet

- About 1 word in 14 is wrong in English, and 1 in 8 in Dutch.
- It does not tell who is speaking.
- The microphone works on a Mac only.
- It still needs an older Blood than our other programs: 0.0.26.
