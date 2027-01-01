title: One door to all AI models.
line: It knows who sells which model, what it costs, and who of your people used it. When one seller is down, it takes another.
shot: draw-aibroker.svg
alt: Apps, people and other Heroes ask the broker, which picks a model at one of five kinds of sellers and writes down the cost
tech: router,agents
---
## The bill at the end of the month

You use AI in five apps. Each has a key of its own, from a company of its own. At the end of the month there are five bills, and nobody knows who or what made them so high.

With a broker, the keys are in one place. Every app asks the broker, and the broker asks the seller.

## You ask for a kind, not for a name

An app should not say "give me exactly this model". Next month there is a better one. So it asks for a **tier**, such as `fast`. You decide which models stand behind that word, and in which order.

```bash
haibroker chat fast "Write a title for this letter"
haibroker usage                 # what it cost, and who asked
```

Does the first seller not answer? Then it takes the next one. A seller that fails five times in a row gets a rest, and is tried again later with one single question.

## It counts to a billionth of a dollar

Models are paid by the piece, and a piece costs next to nothing. Round that, and a million questions give a wrong bill. So it counts in whole billionths of a dollar, and never with a comma.

- **Four kinds of pieces**: what you ask, what the seller still remembers of it, what it has to remember, and the answer. Each has its own price.
- **A limit for each day**, for all together. And one for each key that you hand out.
- **A model with a price that it cannot read is left out.** It is never offered as if it were free.
- **When it cannot write down what a question cost, it keeps that and tries again.** So a full disk gives no free questions.

## What is remembered costs less

Sellers ask much less for the part of a question that they saw a moment ago. That only works when the next question goes to the same model. The broker sees to that, and shows how often it helped.

## Share it with your people

Make a key for a colleague, with a limit in dollars and in questions for each minute. Or let the Hero of a friend ask through yours, over [our network](/tech/network/). You see who used what, and you can take a key back.

It talks with Anthropic, Google, OpenRouter and everybody who speaks as OpenAI does, and with another broker above it.

## And the router?

[The router](/apps/hrouter/) also has a door to models, which is enough for one person. The broker is for when more people and more keys come together, and somebody has to know what it costs.

## How far it is

New, and written again rather than ported: the one in Rust had grown to 144,000 lines and four windows. This one is one app with six screens. **Its tests use a seller that we made up.** It has no manual yet.
