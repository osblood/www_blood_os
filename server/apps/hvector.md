title: Sharp on a stamp. Sharp on a wall.
line: Draw a poster, a logo or an icon from lines and shapes. It has no pixels, so it can be any size.
shot: vector-poster.webp
alt: A poster with a sun, mountains and a pink grid in the drawing app
tech: windows,one-binary
---
## Lines, not dots

A photo is made of dots. Make it large and you see them. A drawing in `hvector` is made of shapes, and the computer draws them again for each size.

It has stars, curves, colours that flow into each other, glow and shadow. It can add shapes together or cut one out of the other.

```pictures
vector-mandala.webp | A flower of twelve petals around a star | Draw one petal, and make copies in a circle.
vector-ribbons.webp | Two ribbons whose colours change from end to end | Two lines, and twelve steps in between.
```

## For the printer and for the web

It reads and writes SVG, which every browser knows, and writes PDF, PNG and JPEG.

```bash
hvector new poster.bvec --preset poster
hvector convert poster.bvec poster.svg
hvector convert poster.bvec poster.pdf
```

There are 73 commands, and the window, the command line and an agent all use the same ones.

## What does not work yet

- **No fonts.** On the screen and in a PNG, letters are drawn with simple lines of our own. In an SVG they are text, so another app shows them with its own font.
- **Glow and shadow are not in an SVG or a PDF.** They are in a PNG. In a PDF, colours that flow into each other become one colour.
- An SVG from another app can look a little different here.
- It is days old, and nobody has made a real poster with it yet that we know of.

It follows [VectorCraft](https://github.com/storytold/vectorcraft), which is open source. The code is written anew.
