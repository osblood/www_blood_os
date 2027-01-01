title: Think it. Measure it. Print it.
line: Design a bracket in 3D or a flat in 2D. Change one step, and the part is made again.
shot: cad-part.webp
alt: A bracket with a hollow tube on it, in the 3D design app
tech: windows,one-binary
---
## A part is a recipe

A plate. A hole in the middle. A tube on top, and a hole in that. `hcad` keeps those steps, and not only the result. Change a step, and the part is made again.

```pictures
cad-flange.webp | A ring with six bolts, and its numbers beside it | One bolt, repeated six times in a circle.
cad-plan.webp | The floor plan of a flat with sizes and a table of rooms | It draws in 2D too: a flat, with its sizes and a table of the rooms.
```

## To the printer

```bash
hcad new bracket.bcad --sample bracket
hcad measure bracket.bcad         # 60 x 40 x 24 mm, and how much material
hcad export bracket.bcad bracket.stl
```

STL is what a 3D printer wants. It also writes OBJ, STEP, DXF and SVG, and the window makes a PDF of a drawing. All of it works by calls too, so a script or an agent can make a part.

## What does not work yet

- **Round is not quite round.** A tube is made of flat faces, as you see in the picture. The sizes and the volume are those of that shape. For a printer that is mostly fine, for a bearing it is not.
- **A STEP file** holds those flat faces too, and not true curves.
- **You cannot type a new size for a step that is there.** Two buttons make it larger or smaller. The numbers with a name, beside the ring in the picture, do nothing yet.
- It is days old. Measure twice before you cut metal.

It is a port of [CADCraft](https://github.com/storytold/cadcraft), which is open source, with more 3D in it.
