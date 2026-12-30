title: Intelligence that you compile
line: Let a model think once, check what it wrote, and then run it without a model. That is Reflex.
apps: hreflex,hagent
---
```drawing
draw-reflex.svg | From a sentence to a run | A model takes part the first time. After that it is not needed.
```

## The problem

An AI agent of today does a job in small steps. It reads, thinks, calls a tool, reads the answer, and thinks again. For each step a large model gets the whole story once more. It is slow, it costs, your data goes through the model, and tomorrow it does it another way.

You do not think about how to ride a bicycle each time. After a while it is a **reflex**.

## The way out

The model gets the question and the list of what can be called. It writes a short program, a *flow*. It does not see your data at all. Then ordinary code takes over.

```
flow company_check "Check every company"

companies = blood_business.crm.company_list_full()
deals = blood_business.deals.deal_list_full()
likely = deals.filter(d, d.probability >= 50)

output names = companies.map(c, c.name)
output coming_in = likely.map(d, d.name)
```

## The compiler says no

This flow looks fine. It is wrong, and it was really refused when we wrote it for this page:

```
OPTIONAL_VALUE likely: left operand may be absent; guard with has()
write `has(d.probability) ? d.probability : <default>` instead of `d.probability`
```

Some deals have no probability. A script would fail on that one Tuesday in March. Here it cannot even start. The answer names the place and the fix, so a model can repair its own work, and usually the second try is right.

It also checks that each method exists, that the types fit, that a list is not empty when you take its first item, and **that you may do this at all**. A flow that may only read cannot hold a call that writes.

```pictures
reflex-editor.webp | The editor with a valid flow | The same flow, repaired: valid, and drawn as steps.
reflex-runs.webp | The list of runs | Each run, with what each step did. They are kept for a day, unless you want it longer.
```

## And then it runs

- What does not need each other runs at the same time.
- A step can try again, wait, or do something else when it fails.
- After a crash it goes on, but only where that is safe. A payment is never sent twice: it says *unknown* and asks you.
- Every step is in the log.

## It remembers

A flow that worked can be saved, with names for what changes: a date, a customer. From then on it runs with new values and no model at all. The hundredth time costs almost nothing.

It can also find by itself that a new question fits an old flow. That part is a setting, and it is off here: we have not used it enough to praise it.

## Is Blood good at this?

```chart
title: Runs finished in sixteen minutes of heavy load. Higher is better.
row: Reflex | 6745 | 1414
```

The Rust number is that of its better build. Blood wrote 463 MB to the disk and Rust 97, mostly because it kept more runs. [The whole story](/blog/sixteen-minutes/).
