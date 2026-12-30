title: A project that tells you what goes wrong.
line: Boards, plans, risks, people and money, connected to each other.
shot: planner-board.webp
alt: A kanban board of the project Maker Shop
tech: schema,reflex
---
## It works out what follows

Most planning tools keep lists. This one knows how the things hang together. A part is 25 days late, so the milestone that needs it moves by 13 days, and it says so **before** you find out in a meeting.

```pictures
planner-today.webp | The page Today with seven things that need attention | Today: what needs you, from all projects.
planner-plan.webp | Milestones with their requirements | The plan: milestones, what they need, and how far that is.
```

## Risks that lead somewhere

In the SWOT page a threat is not a line on a slide. You attach the work that answers it. What has no answer is shown on top, until it has one.

```pictures
planner-swot.webp | Strengths, weaknesses, opportunities and threats | Two risks have no answer yet, and it tells you.
planner-money.webp | Budget, spent and expected costs over time | Money: planned, spent and expected, in one line.
```

## Same as before, underneath

It takes the same calls as our planner in Rust and writes the same file. We tested it in both directions. That is why we dare to change it for the old one.

A project can be shared with another Hero. Each side has a copy, works on when the other is off, and sends its changes later. Between two real machines that was not tried yet.
