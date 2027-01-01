title: Change your mind. The photo is still there.
line: A photo editor with layers. What you do to a picture lies on top of it, so you can take it off again next week.
shot: photo-editor.webp
alt: A sunset over the sea in the photo editor, with seven layers and a curve for the light
tech: windows,one-binary
---
## Nothing is lost

You make the sky warmer. A week later it is too much. In `hphoto` the warmth is a layer of its own: you turn it down, or throw it away, and the photo below was never touched.

There are 17 of such adjustments, 20 filters, and 34 ways in which one layer mixes with the next.

```pictures
photo-histogram.webp | A histogram of the red, green and blue in a picture | See how much light there is, and where.
photo-styles.webp | The window for the shadow and the glow of a layer | A shadow that you can still move tomorrow.
```

## Also without a window

The app that does the work has no screen in it. So a script, a server or an agent can do what you do by hand:

```bash
hphoto new demo.bphoto --width 640 --height 440 --demo
hphoto run demo.bphoto --cmd filter.lens.vignette --params '{"strength":0.45}' --out dark.png
hphoto convert demo.bphoto demo.psd
```

The window is a second app, `hphoto_ui`. Both use the same code, so both make the same picture.

## What does not work yet

- **No fonts.** Letters have one simple shape, as you see in the picture.
- **A Photoshop file keeps the layers, but not all that is in them.** A text becomes an ordinary picture there, and an adjustment does nothing any more, so the colours can change. In its own format, `.bphoto`, everything stays as it was.
- It is days old. Keep a copy of a photo that you love.

It is a port of [PhotoCraft](https://github.com/storytold/photocraft), which is open source. Thank you.
