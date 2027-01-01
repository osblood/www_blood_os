title: One door for all calls
line: A service only does its work. Who asks, from where, and in which language is the job of the router.
apps: hrouter,hproxy
today: Every service builds its own login, web server, API and documentation. Twenty times the same work, and twenty times a bit wrong.
here: One router does it for all. A service has one socket and does its work.
proof: 7× less | processor time for a small call than our own Rust router, at 64 connections
gives: You write what is special about your app. All the rest is there on the first day.
---
```drawing
draw-call.svg | How a call travels to a service | Apps go straight to the service. All others go through the router.
```

## The idea

Most systems give every service a web server, a login, JSON, a rate limit and documentation. So the same hard things are made twenty times, and twenty times a bit wrong.

Our services have **one Unix socket** and a small binary protocol. No port, no HTTP, no JSON, no login. All of that is in one place, and that place is tested a lot.

## What you get for free

When a service starts, the router asks it once: what can you do? The service carries the answer in its own app. From that the router makes:

| For | What |
|---|---|
| a script | JSON-RPC at `/local/<service>/api/<domain>/rpc` |
| an AI agent | every method as a tool over MCP, and `find_tool` to search in them |
| a developer | clients in Python and JavaScript, OpenRPC, and pages to read |
| Reflex | the exact types, to check a flow against |
| another Hero | the same service, over the network |

The machine in the picture has some 8,900 methods. Nobody wrote a tool for an agent by hand.

```pictures
router-mcp.webp | Services with their number of tools | The gateway for agents.
router-overview.webp | The overview of the router | 39 services, found by themselves.
```

## Who are you?

A caller opens a session at the router and sends it along. The service asks the router whose session that is, and then decides by itself what this person may do. A new method is **closed** until somebody opens it.

An agent goes in by the same door as you. There is no back door for it.

## Models are a service too

Chat with a model goes through the router as well. The keys stay there, encrypted. When a provider is down, it takes the next one. A service asks for "a good writer" or "a cheap one", and you decide in one place which model that is.

## What you can do with it

- **Write a service on Monday, and let an agent use it on Monday.** Its methods are tools at once. You write no plugin.
- **Change your AI provider for everything in one place.** No app holds a key, so no app has to change.
- **Give a colleague one method, and not the whole app.** The right is on the call, and not on a login page.
- **Call it from a script** in Python or JavaScript, with a client that was made for you.

## How fast is it?

With 64 connections, 95 microseconds of processor time for a call, and our Rust router 693. Up to 21,698 calls a second in the middle run, on two cores of a busy machine. [How we measured it](/blog/router/).
