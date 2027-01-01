title: The front door of your Hero.
line: A name on the internet, and behind it a service, a folder, a web server, or the Hero of a friend.
shot: proxy-doors.webp
alt: A list of doors: names and what each leads to
tech: web,network
---
## You are behind it right now

This website goes through `hproxy`. You asked for `bloodos.twin.tf`, it found the door with that name, and passed you on.

```bash
hproxy open books.example.org blood_publisher
hproxy folder photos.example.org ~/photos
hproxy doors
hproxy check          # what does not work, and why
```

## Strangers stay strangers

Visitors can write anything in a request. "I am the owner", for instance. The proxy takes away every line that says who somebody is, and tells a service here: this is a stranger. A door to another Hero is different: there your visitors may do what that Hero allows yours, so its owner should allow little. A path that can be read in two ways is refused, because that is how people get in where they should not be.

A door to a name that is public must say which services it gives. Another door cannot even be stored.

There is one way in for yourself: a door with a password, such as for your own Navigator. Who has that password may do all that your Hero may, so take a long one.

## One loop for 8,192 visitors

One thread reads, decides and passes on, for everybody at the same time. A visitor with a slow phone does not hold up others, and does not fill the memory.

On most of our tests it needs about a quarter of the processor time of the Rust proxy, for example 69 microseconds against 325. The Rust one is built to be small, not fast. After the load Blood holds more memory: 79 MB against 33.

We sent **306 requests** to it and to the Rust proxy, and compared the answers. Many of them are the kind that a browser never sends.

## How far it is

It serves this site and four others by itself, `https` included. Before that our Rust proxy stood in front of it.

- **The certificates** in use now were still asked for by the Rust proxy. Getting them from Let's Encrypt is written, and was tried with their test service only. The first real renewal is still to come.
- **The encryption** is done by AWS-LC, a library in C that is used a lot. Our code around it is new, and nobody from outside has looked at it.
- **Only TLS 1.3 and HTTP/1.1.** A very old browser does not get in, and HTTP/2 is not there.
