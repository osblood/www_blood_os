title: A website without a web server
line: How this page came to you, and why the app that made it has no port and never reads a file.
apps: hproxy,hpub
today: A small website needs a web server, a framework, a database, a cookie banner and a monthly update.
here: This site is one app that keeps its pages in memory. It has no port, no cookies and no script of others.
proof: 1 command | opens a site to the world, with a name
gives: What is not there cannot break, leak or need an update.
---
```drawing
draw-web.svg | The way of this page | Five apps on the way, and you do not notice them.
```

## Made once

This site is one app in Blood, `www_blood_os`. When it starts it makes all pages, packs them, and keeps them in memory. Then it answers. It reads nothing from the disk and keeps nothing about you: no cookies, no counter, no script of others.

The texts are Markdown, inside the app. The pages are made with [blood-web](https://github.com/anomalyco/blood-web) by Anomaly.

## No HTTP inside

A service with pages answers one method: *here is what the browser asked, what do I send back?* It is the same binary call as for any other service. So this site is started, stopped and watched like our planner, and it could be on another Hero than its front door. In fact it is: two accounts, two routers, one page.

## The door

[hproxy](/apps/hproxy/) knows which name leads where. It takes away all that a visitor made up about who they are. One loop serves up to 8,192 visitors, and what a slow phone does not take yet stays where it is.

```bash
hproxy open bloodos.example.org www_blood_os
```

That is the whole setup.

## What you can do with it

- **Put a site online from your own Hero**, and keep its text as plain files.
- **Move it to another machine** without a visitor noticing.
- **Show a book, a manual or an app** through the same door.

## Strict with the browser

Each page forbids the browser to run or load anything that is not from here. That is easy when nothing is. It is also why these pages open fast.

You can [read the code of this site](https://github.com/osblood/www_blood_os). It is a good first Blood app to look into.
