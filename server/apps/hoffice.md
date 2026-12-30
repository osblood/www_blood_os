title: Word, Excel and PowerPoint, without Microsoft.
line: It opens the real files, lets you edit them, and leaves alone what you did not touch.
shot: office-sheet.webp
alt: Blood Office with a household budget and a chart
tech: windows,agents
---
## What you do not change stays the same

An office file is full of things that no program knows completely. Most programs read all of it and write it again, and something gets lost. Blood Office changes only the parts that you changed. The rest stays in the file, **byte for byte**.

```pictures
office-doc.webp | A Word document with ribbon and ruler | A Word file, with styles, tables, comments and tracked changes.
office-slides.webp | A presentation with six slides | Slides, with notes and a slide show.
```

## You and an agent, in one document

The window and the agents work in the same program, on the same document. You see each change of the agent at once, and Ctrl+Z takes it back. An agent can also write everything as a tracked change, so you accept or reject it, as you would with a colleague.

```pictures
office-agent.webp | A heading and a table in a Word document | This heading and table were written by an agent, in a document that was open.
```

It has 70 methods for documents, workbooks and presentations. No window is needed for them: an agent on a server can make a report, export it as PDF, and look at a picture of the page before it sends it.

## A document that you can read as text

Any document, workbook or presentation can be written as a **flow**: a script that makes the same file again out of nothing.

```bash
hoffice report.docx --flow report.hflow        # the document as text
hoffice report.hflow --make report.docx        # and back
```

Text you can read, compare with last week, keep in Git, or change with one line. An agent can write one too. And the file that comes out gives the same flow again, letter for letter.

## What does not work yet

- Headers, footers and formulas in Word are shown, not edited.
- There is no font for Arabic and Hebrew yet.
- Files with a password do not open.
