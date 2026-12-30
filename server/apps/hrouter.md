title: The heart. Every call goes through here.
line: It knows each service, who asks, what they may do, and in which language they speak.
shot: router-overview.webp
alt: The overview of the router with 39 running services
tech: router,network
---
## Start a service, and the world can use it

The router looks at which services run, asks each what it can do, and makes the rest. On the machine in these pictures it found **39 services with some 8,900 methods**. For each of them there is, without a line of code:

- an address for programs that speak JSON
- a tool for AI agents, over MCP
- documentation, as pages and as OpenRPC
- clients in Python and JavaScript

```pictures
router-services.webp | A list of services with their state | Services, their methods and whether they are well.
router-mcp.webp | The gateway for agents with tools per service | Every method of every service is a tool for an agent.
```

## Fast, and measured

```chart
title: Processor time for one small call, in microseconds. Lower is better.
row: 1 connection | 239 | 941
row: 8 connections | 141 | 708
row: 64 connections | 95 | 693
row: 256 connections | 93 | 748
```

At rest it holds 49 MB, where our Rust router holds 184 MB. It has 224 threads though, against 12. [All results](/results/) has the rest, and [a post](/blog/router/) tells how we measured.

## What else lives in the heart

A node of the network between Heroes. The encrypted secrets. Access for people and for other Heroes. The door to AI models, with a second model when the first is down. Signing keys. How all that works is on the page about [the router](/tech/router/).
