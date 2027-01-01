title: A network without a middle
line: Two Heroes find each other, prove who they are, and call each other's services. No cloud, no VPN, no fixed address.
apps: hmycelium,hrouter,hchat,hcommunicator,hfoundry
today: Two people who want to work together both need an account at the same company. It sits in the middle of everything they do.
here: Each Hero is a key, and calls the other one straight. The service of a friend looks like one on your own machine.
proof: 0.26 ms | for a message to another Hero and back, on one machine
gives: You share an app as you share a file. Nobody in the middle has to allow it.
---
```drawing
draw-network.svg | Two Heroes over the mesh | The window of Ann opens a socket on her own machine. It does not know that Bob is far away.
```

## Your key is your address

On the internet you are where your cable is. Move, and you have another address. Behind the box of your provider nobody can reach you at all.

In our network a Hero **is** its key. It is made at the first start and stays the same: at home, on a train, in a data centre. You give a friend your key, and that is how they find you.

## Mycelium, inside the router

This is [Mycelium](https://github.com/threefoldtech/mycelium), the network of ThreeFold. We built it in Rust, and worked on it in production for years. Now we wrote the part that we need again in Blood, and it lives **inside** the router. So there is nothing to install, it needs no rights of root, and it changes nothing in the network of your machine.

- **It finds the way by itself.** Nodes tell each other whom they can reach and how fast. When a link breaks, packets take another way.
- **It finds the neighbours.** Two Heroes on one network see each other and link directly. In our test that took two seconds.
- **It is encrypted from end to end**, between the two keys. A node in between passes on packets that it cannot read.
- **It talks with the Rust one.** Our node works in the public network of ThreeFold, between nodes that never heard of Blood.

## A service far away looks like one here

This is the part that we like most. When Ann opens the whiteboard of Bob, her router makes a **socket on her own machine**. Her window opens it as any other. The calls travel as they are, and Bob's router checks her key on each of them.

No account anywhere, and no code in the whiteboard for it. Every service that we make can do this from its first day.

## It is closed until you open it

Knowing a key gives nothing. Bob must allow the key of Ann, and he says what for: one service, one domain, or one method. Two people can also pair with a password that works once, for which we use the handshake of the Noise protocol.

## What you can do with it

- **Open the whiteboard of a friend** in your own window, while it stays on their machine.
- **Move your Hero** from a laptop to a server. Its key goes along, so your friends notice nothing.
- **Let two companies work together** without one of them being a guest in the system of the other.
- **Make an app that works between people**, without running a server for all of them.

## Measured

| A message there and back, on one machine | Blood, linked directly | Rust, over a public node |
|---|--:|--:|
| 64 bytes | 0.26 ms | 2 ms |
| 65,536 bytes | 0.78 ms | 10 ms |
| 1,000,000 bytes | 14 ms | 64 ms |

**This is not a race between two languages.** The Rust routers had discovery off, so their messages left the machine. It shows what a direct link is worth. Through both Blood routers we made 81,195 calls to a service of the other Hero, up to 7,230 a second, and none got lost.

## And for every other app

The node in the router carries the calls of Heroes. There is also [hmycelium](/apps/hmycelium/), the node as an app of its own. It gives the whole machine a network interface, so `ssh`, a browser or a database can use the network too, without knowing it.

## What is not in it

Private networks and names. Those are in the Rust Mycelium. And between two machines far apart we have measured much less than on one.
