title: A meeting with nobody in the middle.
line: Talk, see each other, and show your screen. It goes straight from your machine to theirs, and no company holds the room.
shot: meet-gallery.webp
alt: A meeting of four people with drawn faces; a green line stands around who speaks
tech: network,windows
---
## Who else is in your meeting?

When you call somebody today, the sound and the picture go over the machines of a company. It knows who met whom, when, and for how long. It can also stop the meeting, or ask money for the forty-first minute.

`hmeet` has no such machine. Every seat in the meeting is an app on somebody's own computer, and what you say is sealed for the other before it leaves yours.

## Call a person, not an address

You never type an address of a machine. There are four ways to reach somebody, and they all end at the same key:

| You have | What it is |
|---|---|
| **a contact** | press Call, and it rings there |
| **a name** | such as `@elena.hero`, for who is in your contacts |
| **a link** | somebody sends it to you, and you come to that meeting |
| **the key itself** | it stays the same wherever that person goes |

A contact that you did not check yet says so. Compare the short form of the key once, for instance over the phone, and it is marked as checked.

On the same network two copies find each other by themselves. On another one both of you switch on [our network](/tech/network/) in the settings. Then the key or the link is enough, and the machines in between cannot read what they pass on.

## In the meeting

- **It rings, and they accept or not.** Nothing of your voice or picture goes out before that. You see when they decline, are in another call, or leave.
- **Your own camera**, on a Mac. On Linux there is none yet, and the other sees the first letters of your name.
- **All faces, one speaker, or a screen.** You switch on top.
- **Share your screen**, as the system itself gives it. No part of a browser is in between.
- **Chat** with the other, during the call.
- **A lock on the door** of the room, and a waiting room.

```pictures
meet-network.webp | The meeting with a panel that shows the links to the others and the state of the sound | The panel of the network. It shows how your packets go. The two buttons to try out a bad line are only in the made-up meeting.
```

## When the line is bad

Sound is what counts. You can miss a picture for a second, but not a word. So when the line gets worse it goes down in steps: first the picture gets simpler, then it stops, and at the end only the voice is left.

What arrives too late is thrown away. So you hear what is said now, and not what was said a second ago.

## How far it is

**This is a first version of 1 January 2027.** The people in the pictures are drawn, and the meeting of four is made up: `hmeet --demo` shows it. A real call has two people.

What its tests show: two windows on one Mac find each other, ring, see each other's camera and leave, directly and over our network. Sound and a shared screen go across with a made-up voice and a drawn screen. The echo is taken out of a made-up sound.

What is not there yet, or was not tried:

- **A call between two different machines.** We have no record of one yet.
- **A camera on Linux.**
- **Votes, raised hands and recording.** You see them only in the made-up meeting.
- **The sound is packed in a simple way**, which takes more of your line than it should.
- **On the same network it still uses its own piece of network.** That one has the same key for all your calls.
- **Two people at most**, for now.
- **The encryption is not good enough for secrets yet**, and nobody from outside has looked at it.
