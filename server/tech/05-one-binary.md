title: One app is one file
line: Server, command line, schemas, screens and flows in a single file. Copy it, start it, done.
apps: hplanner,hlab
today: An app is a server, a website, a database, settings and a page that says how they fit together. One day they do not.
here: All of it is in one file. Copy it, start it, done.
proof: 24 MB | for the whole router. The one in Rust is 141 MB
gives: No containers to stack and no manual to follow. An update is one file, and so is the way back.
---
```drawing
draw-binary.svg | What goes into one app | No installer, no folder with a thousand files, no second download.
```

## Nothing can get lost

An application of today is a server, a website, a database, a file with settings, documentation, and a page that says how these fit together. They come from different places, and one day they do not fit.

Ours is one file. Its description cannot be older than its server, because it is **inside** it.

```bash
hplanner --start        # it runs, and starts again after a crash
hplanner --status
hplanner --logs -f
hplanner --meta         # every file that is inside
hplanner --stop
```

All our apps know the same commands. Learn one, and you know them all.

## What you can do with it

- **Give somebody an app as a file.** They start it, and it has its screens, its commands and its documentation.
- **Go back in a second.** The version of yesterday is a file too.
- **Run a whole office on a small machine.** There is no runtime below and no browser inside.

## They are small

| | Rust | Blood |
|---|--:|--:|
| The router | 141 MB | 24 MB |
| Reflex | 107 MB | 23 MB |
| The planner | 64 MB | 15 MB |
| Foundry | 50 MB | 12 MB |
| The proxy | 37 MB | 13 MB |

The two do not hold exactly the same. The Rust router has a user interface in it, for example, so that one is not a fair fight.

A window has no browser inside, so most are 10 to 13 MB.

## The screens are inside too

A service carries its own screens, about as text. The Navigator asks for them and draws them. So a new service has a window on the day it is born, also on the machine of a friend who lets you in.

```pictures
proxy-doors.webp | The screen of the proxy | This screen came out of the app of the proxy.
pub-books.webp | The screen of the publisher | And this one out of the publisher.
```

## An update is one step

Put the new file in the place of the old one, and start it again. When it is no good, put the old one back.
