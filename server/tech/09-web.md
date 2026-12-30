title: A website without a web server
line: How this page came to you, and why the program that made it has no port and never reads a file.
apps: hproxy,hpub
---
```drawing
draw-web.svg | The way of this page | Five programs on the way, and you do not notice them.
```

## Made once

This site is one program in Blood, `www_blood_os`. When it starts it makes all pages, packs them, and keeps them in memory. Then it answers. It reads nothing from the disk and keeps nothing about you: no cookies, no counter, no script of others.

The texts are Markdown, inside the program. The pages are made with [blood-web](https://github.com/anomalyco/blood-web) by Anomaly.

## No HTTP inside

A service with pages answers one method: *here is what the browser asked, what do I send back?* It is the same binary call as for any other service. So this site is started, stopped and watched like our planner, and it could be on another Hero than its front door. In fact it is: two accounts, two routers, one page.

## The door

[hproxy](/programs/hproxy/) knows which name leads where. It takes away all that a visitor made up about who they are. One loop serves up to 8,192 visitors, and what a slow phone does not take yet stays where it is.

```bash
hproxy open bloodos.example.org www_blood_os
```

That is the whole setup.

## Strict with the browser

Each page forbids the browser to run or load anything that is not from here. That is easy when nothing is. It is also why these pages open fast.

You can [read the code of this site](https://forge.ourworld.tf/blood_code/www_blood_os). It is a good first Blood program to look into.
