title: Say what you want to hear.
line: A few words become a song, with the notes, the separate tracks and a cover. On your own machine.
shot: music-create.webp
alt: The music studio with a list of songs, a waveform, the lyrics and the score
tech: windows,one-binary
---
## You keep the notes

Most music from AI is one closed file. `hmusic` also gives you the score. Move a note, set it higher, make the drums softer, and play it again.

```pictures
music-studio.webp | Notes on a grid, and a mixer with vocals, drums, bass and harmony | The notes, and four tracks to mix.
music-spin.webp | A record with buttons for style, instrument and mood | Or let it go on, one song after the other.
```

You get the song as FLAC or WAV, the four tracks apart, MIDI for another program, and sheet music to print. There are 200 examples to begin with.

```bash
hmusic examples --family jazz
hmusic run --example 009 -o duet.flac
```

## Two engines, and they are very different

- **The small one is ours, in Blood.** It is in the program and works at once, without a graphics card. But it plays simple tones, as an old game computer does. Where the singer should be, you hear a melody without words.
- **The large one is ACE Music V1 Flash**, an open AI model. That one makes real songs with singing. It is not written in Blood: it runs beside our program, on a Mac with Apple silicon, after a download of about 13 GB.

All songs in the pictures were made with the small one.

## What does not work yet

- The large model does not run on Linux with us.
- We have not measured how fast or how good it is.
- A "music video" is one picture so far, and not a film.

It follows [ACE Music V1 Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash). Thank you to its makers.
