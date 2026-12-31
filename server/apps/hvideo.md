title: Short videos, on your own machine.
line: Put clips in a row, add a title, captions and an effect. No account, no watermark, no upload.
shot: video-editor.webp
alt: The video editor with clips, a title, captions and music on a timeline
tech: windows,one-binary
---
## Made for the short ones

`hvideo` opens the video files that you have, shows them on a timeline, and plays them. There are 169 effects, filters and transitions, and you can search in them.

```pictures
video-effects.webp | A list of effects with a search field | 169 of them, by name.
video-color.webp | Colour settings with a waveform and a colour scope | Colours, with the instruments beside them.
```

## Also without the window

Projects are plain text files, and a second program without a screen works on them. A script can ask what is in one, take the captions out, or export it.

```bash
hvideo new demo.bvideo --demo
hvideo srt demo.bvideo            # the captions as a file
hvideo catalogue glitch           # look for an effect
```

## What does not work yet

We exported a project of three clips and looked at the file. The window shows more than you get.

- **The file has no sound.**
- **Titles and captions are not in it**, and each clip is there from its beginning to its end, one after the other. The colours are in it.
- **It does not write down speech yet.** The button is there, and fills in example words that have nothing to do with your video. [hvoice](/programs/hvoice/) can do it; the two are not connected.
- **An agent cannot work on your project yet.** `hvideo --mcp` is there for that, but it only knows the example.
- A spoken voice is made by the Mac, so on Linux there is none.
- It needs `ffmpeg` on your machine to open and write video.

It is a port of [Concat](https://github.com/jub0t/concat), which is open source.
