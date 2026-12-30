title: Windows without a browser
line: Drawn on the graphics card, as in a game. And a test can use them without a screen.
apps: hnav,hboard
---
```drawing
draw-window.svg | One window, on the screen or in memory | The same window for you, for a test and for an agent.
```

## Why not a web page?

Many programs on your computer are a website with a browser around it. Each brings its own browser, of a hundred megabytes and more. Every click goes through layers that were made to show documents.

Our windows are made with [PoraUI](https://porabuild.com/poraui) by Porabuild: 82 native components in Blood, drawn on the graphics card. Buttons, tables, charts, dialogs, dates.

```pictures
biz-map.webp | The map of the business program | hbiz
board-full.webp | A whiteboard | hboard
nav-charts.webp | Charts in the Navigator | hnav
planner-money.webp | A chart with budget and costs | hplanner
```

## Three parts, and no more

- **State**: all that the window knows.
- **draw**: makes the picture from the state. It changes nothing.
- **on**: gets a message, such as a click, and changes the state.

Then `draw` runs again. There is no fourth thing where a bug can hide.

## A window that you can test

Usually a window is what nobody tests, because you need a screen and a hand. Ours can run **in memory**. A test reads what is on it, clicks, types, takes a picture, and checks that no text lies over another.

```python
with Ui() as ui:
    ui("ui_click", window="test_one", on="Save")
    assert "Saved" in ui("ui_elements", window="test_one")
```

An AI agent can do the same. That is how the pictures under [Programs](/programs/) were made: an agent opened the programs on a server without a screen, filled them with invented data, clicked through them, and looked at each picture.

## What to know first

You need Linux or a Mac. A window cannot be opened in your browser, so you have to install it.
