title: Describe it once.
line: A schema says what a service can do. The types, the client, the storage and the tools come out of it.
shot: draw-schema.svg
alt: One schema becomes types, client, storage, tools and documentation
tech: schema,one-binary
---
## You write this

```
# Where an item is.
Place = {
  x:        f64 # left
  y:        f64 # top
  width:    f64
  height:   f64
  rotation: f64
}

canvas_change(req: Change) -> Changed
```

## You get this

Everything in the drawing above: the types, a client, methods to store and find things, tools for agents, and documentation. The part that you write is what the methods do.

## Rust and Blood say exactly the same

Each method has an id, made from its name and its types. We compared the ids of **7,889 methods in 59 services**, made by the Rust program and by this one. All 7,889 are the same. So a window in Blood can call a service in Rust, and the other way round, without either knowing.

## When you change the schema

The generated part is made again. Your part is never touched. And the compiler tells you each place that has to follow.

More about this on [the page about schemas](/tech/schema/).
