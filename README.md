# www_blood_os

The public website of Blood OS, written in the language [Blood](https://blood-lang.org) with [blood-web](https://github.com/anomalyco/blood-web). By the open-source team of [OurWorld](https://ourworld.tf).

It is one program with all pages, fonts and pictures inside. It opens no port: it answers the domain `http` on `rpc_bin.sock`, and a proxy ([blood_proxy](https://forge.ourworld.tf/blood_code/blood_proxy)) puts a name on it.

```bash
make            # shows all it can do
make run        # builds it, installs it, and starts it under hero_proc
make check      # what must be good before a push
make test-integration   # the installed service
make export     # the site as files in target/site
hproxy open www.example.org www_blood_os     # a name for it
```

It needs Blood 0.0.28, and `blood_lib` and `blood_oschema` beside this repo.

| Where | What |
|---|---|
| `server/posts/` | the blog: one Markdown file per post, `<date>-<name>.md` |
| `server/home.blood`, `pages.blood`, `programs.blood` | the pages |
| `server/shell.blood`, `chart.blood` | what every page has, and the bars |
| `server/site.blood` | which page is where, and the answer to a visitor |
| `server/assets/` | style, fonts, pictures. Each gets an address with its hash |

## A new post

```markdown
title: What it is called
line: One sentence for the list
date: 30 December 2026
by: Your name
---
The text, in Markdown.
```

A block ```` ```chart ```` with a line `title: ...` and lines `row: name | blood | rust` becomes bars. The tests look at every post and every link.

`make manual` takes the newest manual from `blood_home`.

Apache License 2.0, Copyright 2026 Incubaid NV, Belgium. See NOTICE for the fonts and the script of others.
