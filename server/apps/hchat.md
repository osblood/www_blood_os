title: A group chat without a server.
line: Write to one person or to 200. The messages live with the people in the group, and nowhere else.
shot: chat.webp
alt: A chat between two people, with an answer to an earlier message
tech: windows,network
---
## Like the one you use now

Write, answer to one message, change what you said, or take it back for everybody. Pin what matters, silence what is too loud, and search in all of it. It feels like Telegram.

## The ticks tell the truth

| You see | It means |
|---|---|
| A clock | it is only on your own Hero |
| One tick | in a group: it is safe, on the disks of three Heroes |
| Two ticks | everybody who is around has it |
| Two green ticks | everybody has read it |

## Groups without a server

This is our favourite part. Each member numbers their own messages: 1, 2, 3. Two Heroes compare their lists and see **exactly** what is missing.

```drawing
draw-groups.svg | Members compare lists and fetch what they lack | One tick means that three Heroes have it on disk. Then you can close your laptop.
```

- **You write and leave.** The others pass it on to each other.
- **You come back after a month.** Your Hero fetches the rest from whoever is there.
- **You are new.** You get all that was said before, and it does not count as 4,000 unread messages.
- **More than one can be in charge.** Administrators add and remove people. When the last one leaves, the member who was there longest takes over.
- **A Hero can only keep copies.** It writes nothing, and it is always on. Good for a small group.
- **Code belongs to it too.** Link a repository of [Foundry](/programs/hfoundry/) to a group, and give its members their rights there.

We tried this with four Heroes in containers. We cut the network, killed them while they wrote, and let three of them write 400 messages each at the same time. In the end all of them had the same list.

## What does not work yet

- **No files or pictures.**
- No reactions, no `@name`, no "is typing", no calls.
- No sign on your screen when the window is closed.
- It was not tried between two machines far apart.
- Your routers can read what passes through them.
- Telegram and WhatsApp in the same place are [coming soon](/programs/hcommunicator/).
