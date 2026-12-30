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

## Small enough to read

The whole node is some 3,600 lines, with its tests. It is a **library** first, so another program in Blood can have the network inside, without anything to install. The service around it is only a few hundred lines more.

It asks for few rights. The interface can be made once by the administrator, for one user. After that the node runs as that user, without any rights of root.

## How far it is

The network has years behind it, this program does not: its first version is of **30 December 2026**. For work that must not stop, the one in Rust is still the one to take. The test starts three nodes on one machine, two with their own network interface and one between them, and sends pings, large packets, messages of 16 MB and a traceroute over them. It also reaches the node in Rust on that machine.

What is not there: other systems than Linux for the interface, QUIC, private networks and names. And nobody from outside has reviewed the encryption yet. So try it, look into it, and do not trust your life to it.
