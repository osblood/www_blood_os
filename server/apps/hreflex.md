title: Think once. Then run it a thousand times.
line: A sentence becomes a small checked program, made only of calls to your services.
shot: reflex-editor.webp
alt: The flow editor with a checked flow and its steps
tech: reflex,router
---
## Not another chatbot

An agent that thinks at each step is slow, costs money each time, and does it a bit differently each time. Reflex lets the model think **once**. What comes out is a flow. A compiler checks it. From then on a machine runs it, without a model.

```pictures
reflex-ask.webp | The page where one asks in plain words | Ask in plain words, and choose how far it may go.
reflex-runs.webp | A list of runs that succeeded | Each run with its steps. They are kept for a day, unless you want it longer.
reflex-catalog.webp | A catalogue of services and actions | What a flow can call: all that the router knows.
```

## A flow looks like this

```
# Every company in one look, and the deals that will probably come in.
flow company_check "Check every company"

companies = blood_business.crm.company_list_full()
deals = blood_business.deals.deal_list_full()

likely = deals.filter(d, has(d.probability) && d.probability >= 50)

output names = companies.map(c, c.name)
output coming_in = likely.map(d, d.name)
```

The first two lines do not need each other, so they run at the same time. You did not have to say that.

## First in Rust, now in Blood

We developed it in Rust, and then ported it to Blood. The Blood version now does the flows on one of our own machines. Under sixteen minutes of heavy load it finished 6,745 runs, the best Rust build 1,414. [Read that post](/blog/sixteen-minutes/), with the disk space that it lost on.
