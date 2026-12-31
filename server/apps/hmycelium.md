title: Every machine gets an address of its own. For ever.
line: One encrypted network over all your machines, wherever they stand. Any program can use it, also one that never heard of us.
shot: draw-mycelium.svg
alt: A laptop, a phone link and a server that reach each other by addresses that belong to their keys, over a node in between
tech: network,router
---
## The internet forgot something

Once every computer on the internet could call every other one. Today your laptop sits behind the box of your provider, your server behind a firewall, and between them you need a cloud, a VPN, or a company that you must trust.

`hmycelium` gives that back. Start it, and the machine has an address that nobody can take away, because **the address is made from its key**. Keep the key, and you keep the address. Take the laptop to another country: same address. No provider hands it out, no server keeps a list, and nobody can send you a packet in the name of somebody else.

```bash
hmycelium status                  # the key and the address of this machine
hmycelium ping 4c2:91f:...        # there and back, wherever it stands
hmycelium set interface myc0      # from now on: for all programs
```

## Years in production, in Rust

This idea is not new for us. We built [Mycelium](https://github.com/threefoldtech/mycelium) in Rust, and worked on it **in production for years**. The hard questions of such a network were answered there: how nodes find the way, what happens when a link breaks, how a packet stays closed for everybody in between.

So the Blood version does not start from an idea. It starts from a protocol that has proven itself, and it keeps to that protocol. What is new is the program, not the network.

## All your programs, unchanged

That last line is the exciting one. It makes a **network interface**, as if you had put a second network card in the machine. From then on `ssh`, a browser, a database, a game: every program that knows IPv6 reaches your other machines. It does not notice that there is encryption, or that the packets go over three other nodes.

The node inside [our router](/tech/router/) carries calls between Heroes, and nothing else. This one carries everything.

## It finds the way, and finds another one

There is no middle that knows the map. Each node tells its neighbours whom it can reach and how long that takes. Out of that small talk comes the shortest way, for everybody.

- **You need one neighbour to reach all.** Two machines that cannot see each other go over a third one.
- **A link breaks?** The packets take another way. Your address stays the same, so your programs need not know.
- **In between they see nothing.** A packet is sealed for the node that it goes to. Those on the way pass on what they cannot read.
- **On the same network** two nodes find each other by themselves, and talk directly.

And because the rules are the same, a node in Blood stands in one network with the nodes in Rust that have been running for years.

## Messages, for when no connection fits

A program can also send a message to a key: up to 16 MB, on a topic, with an answer when it wants one. The node cuts it up, sends again what got lost, and says whether it arrived and whether somebody read it. No address, no port, no queue in a cloud.

[Foundry](/programs/hfoundry/) brings code from one Hero to another with messages like these, through the node in the router.

## Measured beside the one in Rust

Both nodes on one machine, one processor core for each, in the same minutes.

```chart
title: TCP through the network, in Mbit per second. Higher is better.
row: one stream | 896 | 158
row: eight streams | 904 | 131
row: one stream, far away | 214 | 172
```

```chart
title: 64 bytes there and back, in microseconds. Lower is better.
row: the median | 77 | 269
row: the slowest 1% | 1532 | 3112
```

"Far away" is made on the same machine: 20 ms there and back, and one packet in a thousand gets lost. There the link sets the limit, and the lead is small. **The slowest 1% of the answers under load is then worse than in Rust: 246 ms against 98.**

Read this with care. The machine was busy, and between runs the numbers differ by a factor of two. The order stayed the same. We do not know why the Rust program needs so much processor time here; it may do better elsewhere. With real network cards we have not measured. [All numbers, and how they were made](https://forge.ourworld.tf/blood_code/blood_mycelium/src/branch/development/docs/blood_mycelium_manual/08_measured.md).

## Over QUIC, when the line is bad

A link can go over TCP or over QUIC. With TCP, one lost packet holds up all that come after it. With QUIC it does not. The same test, with links over QUIC:

```chart
title: TCP through the network, links over QUIC, in Mbit per second. Higher is better.
row: one stream | 2033 | 273
row: one stream, far away | 369 | 103
row: eight streams, far away | 465 | 37
```

Why so much apart on a bad line? The Rust program slows down at every lost packet. Ours measures how much the line can take, and goes on.

## Small enough to read

The whole node is some 4,800 lines, with its tests. For QUIC it uses two libraries in C that others made: ngtcp2 and picotls. It is a **library** first, so another program in Blood can have the network inside, without anything to install. The service around it is only a few hundred lines more.

It asks for few rights. The interface can be made once by the administrator, for one user. After that the node runs as that user, without any rights of root.

## How far it is

The network has years behind it. The version in Blood is younger, and was tested on one machine so far. For work that must not stop, the one in Rust is still the one to take. The test starts three nodes on one machine, two with their own network interface and one between them, and sends pings, large packets, messages of 16 MB and a traceroute over them. It also reaches the node in Rust on that machine.

Not tested yet: two machines in different places, a Mac, and running for a long time.

What is not there: other systems than Linux for the interface, private networks and names. Nobody from outside has reviewed the encryption yet. It also has no forward secrecy: who gets hold of a key later can read what was recorded before. So try it, look into it, and do not trust your life to it.
