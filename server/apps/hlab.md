title: One command, and all of it is there.
line: It installs Blood, builds the programs, starts them, and brings them up to date.
shot: lab-apps.webp
alt: The programs that are installed on a machine
tech: one-binary,schema
---
## This is where you start

```bash
hlab install            # what is missing or old, and nothing else
hlab services           # what runs
hlab update             # everything to the last version
```

It gets what is missing, builds it, and starts it. Run it again tomorrow: when nothing is new, nothing happens.

```pictures
lab-build.webp | A list of programs to build with options | Choose what to build. Whole programs take seconds to a few minutes.
lab-skills.webp | A list of skills for agents | Skills for coding agents, so that they know our tools.
```

## Looking changes nothing

`hlab service NAME` shows a service. It does not install it. Most commands have `--dry-run`, an option that it does not know is an error, and nothing is committed unless you ask. We learned that from our first tool, which was a bit too helpful.

Ready? [Start here](/start/).
