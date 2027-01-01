title: A cutting room on your desk.
line: A timeline with tracks, colours that you can measure, and a mixer for the sound.
shot: film-timeline.webp
alt: The film editor with two monitors and a timeline with four tracks
tech: windows,one-binary
---
## Cut on the exact frame

Film has 24 pictures in a second, television 25 or 29.97. Apps that round those numbers drift: after an hour the lips are no longer with the voice. `hfilm` counts in very small whole steps that fit all of them, so nothing is rounded.

```pictures
film-color.webp | The colour screen with a green waveform and a round colour scope | Colour, with instruments beside it. Your eye gets used to a picture, these do not.
film-audio.webp | The mixer with a channel for each track | Each track has its own channel: louder, softer, left or right.
```

## It talks to the others

It writes the lists that other editors read: EDL, FCPXML and OpenTimelineIO. So you can make the rough cut here and finish it elsewhere.

```bash
hfilm new demo.bfilm --demo --fps 24
hfilm frame --project demo.bfilm --at 00:00:03:00 --out frame.png
hfilm edl --project demo.bfilm --out cut.edl
```

## What does not work yet

- **It does not open video files.** Not an mp4, not a mov. It works with still pictures, WAV sound, titles and test pictures of its own.
- **It does not write video files.** You get single pictures, a row of pictures, or the sound as WAV.
- **Echo and some other buttons of the mixer do nothing yet**, and the tone sliders only change how loud a track is.
- For video files, look at [hvideo](/apps/hvideo/). That one has other gaps.

So this is the inside of an editor, and not one for your holiday film yet. It is a port of [FilmCraft](https://github.com/storytold/filmcraft), which is open source.
