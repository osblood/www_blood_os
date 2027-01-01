title: Windows without a browser
line: Drawn on the graphics card, as in a game. And a test can use them without a screen.
apps: hnav,hboard
today: Many apps are a website with a browser around it, and each brings a browser of its own. Nobody tests the window, because that takes a hand and a screen.
here: Real windows, drawn on the graphics card. A test or an agent can use them without a screen.
proof: 10 to 13 MB | for most windows, with everything in it
gives: Apps that feel quick, and an agent that can check its own work by looking at it.
---
```drawing
draw-window.svg | One window, on the screen or in memory | The same window for you, for a test and for an agent.
```

## Why not a web page?

Many apps on your computer are a website with a browser around it. Each brings its own browser, of a hundred megabytes and more. Every click goes through layers that were made to show documents.

Our windows are made with [PoraUI](https://porabuild.com/poraui) by Porabuild: 82 native components in Blood, drawn on the graphics card. Buttons, tables, charts, dialogs, dates.

```pictures
biz-map.webp | The map of the business app | hbiz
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

An AI agent can do the same. That is how the pictures under [Apps](/apps/) were made: an agent opened the apps on a server without a screen, filled them with invented data, clicked through them, and looked at each picture.

## What you can do with it

- **Let an agent build a screen and look at it.** It clicks, sees what is wrong, and repairs it.
- **Test every button at night**, on a server without a screen.
- **Make tools as heavy as film, photo and 3D**, in the same way as a list of contacts. [We did](/apps/).

## What to know first

You need Linux or a Mac. A window cannot be opened in your browser, so you have to install it.
