title: One remote control for all coding agents.
line: Claude Code, Codex, Gemini, Kimi and our own. You start them, follow them and stop them in one and the same way.
shot: draw-acp.svg
alt: Windows, flows and other Heroes ask hacp, which starts and watches five kinds of coding agents
tech: agents,schema
---
## Each agent has its own ways

You may like one agent for hard problems and another for quick ones. But each has its own screen, its own way to sign in, and its own idea of what it may do without asking. And when you want another app to start one, you begin again for each of them.

There is a common language for this: the **Agent Client Protocol**, ACP. `hacp` speaks it with every agent, and gives all your other apps one door.

## It knows eight

| Agent | Who makes it |
|---|---|
| Claude Code | Anthropic |
| Codex | OpenAI |
| Gemini CLI and Antigravity CLI | Google |
| Kimi Code | Moonshot |
| [hagent](/apps/hagent/), Hero Agent and Hero Agent Coder | we |

One more is a small text file. For each it says whether it is ready, has to be installed, or needs you to sign in, and what to do next.

```bash
hacp agents                               # which there are, and whether they are ready
hacp new claude ~/hero/code/my_app        # open a session in this folder
S=...                                     # the name of the session, which `new` gives
hacp prompt $S "add a test for dates"
hacp transcript $S                        # what it did
hacp approve $S 7 allow_once              # it asked, and you say yes
```

## It asks you, and waits

When an agent wants to do something that needs a yes, the session stops and says so. You answer from a window, from the command line, or from another Hero.

You can say beforehand what is always fine: this tool, or this tool only for this folder. Such a rule holds for the tool that you meant. Another one that calls itself the same does not get through.

- **Files that it asks us for stay inside the folder** of the session. Also a link that points outside does not help.
- **Your keys are taken out** of the errors that it writes down. They come from the encrypted secrets of [the router](/apps/hrouter/).
- **An agent starts its own commands itself**, with your rights. That we cannot see. Who wants a closed room for that looks at [hagent](/apps/hagent/).

## It stays when you go

A session is kept: what you asked, what it thought, what it did. Close the window, come back tomorrow, and go on. A session can also run on another Hero, with the files that are there, while you look from here.

A **profile** keeps how you like to work: which agent, what it should know, which tools it may use. Then starting one is a single word.

## How far it is

New. It takes the same calls as the one in Rust, so its windows and flows come along unchanged. **Its tests use an agent that we made up**, which answers as a real one should. With the real agents it still has to prove itself, one by one.
