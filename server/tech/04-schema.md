title: Say it once
line: A schema of a few lines gives you types, a client, storage, documentation and tools for agents, the same in Rust and in Blood.
apps: hoschema,hbiz
---
```drawing
draw-schema.svg | What is made from a schema | You write the schema, and what the methods do.
```

## Written for people

```
Bend = {
  x: f64
  y: f64
}

# Connector [rootobject]
Connector = {
  board_sid:    str @ref(board:Board) @index
  route:        LineRoute = "curved"
  label:        str
  stroke_width: f64 = 2.0
}
```

That is a piece of our whiteboard. `[rootobject]` means: keep these. Now there are methods to get, set, find, delete and export connectors, and you wrote none of them. `@ref` means that the board must exist. The store checks it at each write.

## Mistakes stop early

A schema is a promise. When a window asks for something that the service does not have, that is found **when you compile**, not by the person who clicks.

And each method has an id that is made from its name and types. When two programs do not mean the same thing, the call is refused. It is never half understood.

## Why this made the port possible

We had 59 services in Rust, with a schema each. We wrote a new generator in Blood, held it next to the old one, and compared 7,889 methods. **All 7,889 were the same.** From that moment a Blood service could take the place of a Rust one, and nobody had to change a window, a script or an agent.

It is also the reason why the port of a large service took days.

## What it cannot do

It is not faster than Rust: the first service that we measured answered 60 to 70% as many small questions a second as the Rust one. And a few rare types are refused, with the line and the reason.
