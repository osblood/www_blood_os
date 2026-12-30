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

Visitors can write anything in a request. "I am the owner", for instance. The proxy takes away every line that says who somebody is, and tells the service: this is a stranger. A path that can be read in two ways is refused, because that is how people get in where they should not be.

A door to a name that is public must say which services it gives. Another door cannot even be stored.

## One loop for 8,192 visitors

One thread reads, decides and passes on, for everybody at the same time. A visitor with a slow phone does not hold up others, and does not fill the memory.

We sent **306 requests** to it and to the Rust proxy, and compared the answers. Many of them are the kind that a browser never sends.

## How far it is

It runs in front of this site. Certificates work too, but were only tried against a test server. So for now our Rust proxy stands before it for the `https` part.
