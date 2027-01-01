#!/usr/bin/env python3
"""The drawings of the pages under /tech/, all in one style. Writes server/assets/draw-<name>.svg."""
import pathlib, re
OUT = pathlib.Path(__file__).resolve().parent.parent / "server/assets"
RED, INK, DIM, LINE, BOX, EDGE = "#ff4258", "#f4f1ee", "#c9c3bc", "#4a4440", "#161413", "#3a3431"

# Each colour on a light page. Every colour of a drawing must be in here.
LIGHT = {"#ff4258": "#dc1f3a", "#f4f1ee": "#17120f", "#c9c3bc": "#5a504a", "#4a4440": "#b3a9a2", "#161413": "#f7f4f2", "#3a3431": "#cfc5bf", "#0a0a0a": "#ffffff", "#f0b54a": "#8a5a00",
    "#161618": "#f7f4f2", "#343230": "#cfc5bf", "#94918b": "#5a504a", "#d8d5cf": "#3a322d", "#f4f2ee": "#17120f"}


def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Drawing:
    def __init__(self, name, width, height, says):
        self.name, self.out = name, [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" font-family="ui-monospace, Menlo, Consolas, \'DejaVu Sans Mono\', monospace" role="img" aria-label="{esc(says)}">',
            f'<defs><marker id="r" markerWidth="9" markerHeight="8" refX="8" refY="4" orient="auto"><path d="M0 0L9 4L0 8z" fill="{RED}"/></marker><marker id="d" markerWidth="9" markerHeight="8" refX="8" refY="4" orient="auto"><path d="M0 0L9 4L0 8z" fill="{DIM}"/></marker></defs>',
            f'<rect width="{width}" height="{height}" fill="#0a0a0a"/>']

    def text(self, x, y, s, size=14, fill=DIM, bold=False, middle=False):
        self.out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}"{" font-weight=\"600\"" if bold else ""}{" text-anchor=\"middle\"" if middle else ""}>{esc(s)}</text>')

    def head(self, x, y, s):
        self.out.append(f'<rect x="{x}" y="{y}" width="{len(s) * 8.6 + 16:.0f}" height="24" fill="{RED}"/>')
        self.text(x + 8, y + 17, s, 14, "#0a0a0a", True)

    def box(self, x, y, w, h, title, lines=(), red=False):
        self.out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{BOX}" stroke="{RED if red else EDGE}" stroke-width="{2 if red else 1.5}"/>')
        self.text(x + 14, y + 26, title, 15, INK, True)
        for i, l in enumerate(lines): self.text(x + 14, y + 49 + i * 20, l, 13)

    def line(self, *points, red=True, dash=False, start=False):
        color, m = (RED, "r") if red else (DIM, "d")
        self.out.append(f'<polyline points="{" ".join(f"{x},{y}" for x, y in points)}" fill="none" stroke="{color}" stroke-width="2"{" stroke-dasharray=\"5 5\"" if dash else ""} marker-end="url(#{m})"{f" marker-start=\"url(#{m}s)\"" if start else ""}/>')

    def save(self):
        text = "\n".join(self.out + ["</svg>", ""])
        (OUT / f"draw-{self.name}.svg").write_text(text)
        (OUT / f"draw-{self.name}-light.svg").write_text(re.sub("#[0-9a-f]{6}", lambda m: LIGHT[m[0]], text))


d = Drawing("map", 960, 470, "The parts of Blood OS and how they stand on each other")
d.head(20, 20, "YOU"); d.box(20, 54, 210, 76, "Windows", ["PoraUI, on the GPU"]); d.box(250, 54, 210, 76, "Agents", ["behind a gate"]); d.box(480, 54, 210, 76, "The web", ["through the proxy"]); d.box(710, 54, 230, 76, "Another Hero", ["over the mesh"])
d.box(20, 180, 920, 80, "The router", ["who calls, what they may do, where it goes, and in which form"], True)
for x in (125, 355, 585, 825): d.line((x, 130), (x, 178))
d.head(20, 290, "SERVICES, ONE FILE EACH")
for i, (a, b) in enumerate([("Reflex", "checked flows"), ("Whiteboard", "boards"), ("Planner", "projects"), ("Business", "13 domains"), ("Office", "documents"), ("Foundry", "history")]): d.box(20 + i * 155, 324, 145, 70, a, [b], a == "Reflex")
d.line((480, 260), (480, 322)); d.text(20, 436, "Every service has a schema. The types, the client, the tools for agents and the"); d.text(20, 456, "documentation are made from it."); d.save()

d = Drawing("hero-os", 960, 560, "Hero OS is all the apps together, on your own machine")
d.box(20, 20, 290, 62, "You", ["in windows"]); d.box(335, 20, 290, 62, "Your agents", ["they ask first"]); d.box(650, 20, 290, 62, "Other Heroes", ["friends, colleagues"])
for x in (165, 480, 795): d.line((x, 82), (x, 128))
d.out.append(f'<rect x="20" y="130" width="920" height="330" rx="10" fill="none" stroke="{RED}" stroke-width="2"/>')
d.head(40, 150, "HERO OS")
d.box(40, 190, 430, 116, "To work with", ["mail, chat, calendar, contacts", "projects, boards, documents", "code, a whole company"]); d.box(490, 190, 430, 116, "To create with", ["photos, drawings, 3D", "film and video", "music"])
d.box(40, 324, 430, 116, "Underneath", ["the router, the network, the proxy", "data, search, flows, agents", "what keeps it all running"]); d.box(490, 324, 430, 116, "To build with", ["books from text", "services from a schema", "what installs and updates"])
d.line((480, 460), (480, 484)); d.box(20, 486, 920, 54, "Your own machine: Linux or a Mac, at home or rented"); d.save()

d = Drawing("network", 960, 460, "Two Heroes connect to each other over the mesh")
d.head(20, 20, "HERO OF ANN"); d.head(690, 20, "HERO OF BOB")
d.box(20, 58, 250, 92, "hchat", ["opens a socket on its own", "machine, as always"]); d.box(20, 210, 250, 130, "Router", ["key: her identity", "a Mycelium node inside", "encrypts end to end"], True)
d.box(690, 210, 250, 130, "Router", ["key: his identity", "checks the grant of her key", "then passes the call on"], True); d.box(690, 58, 250, 92, "hcommunicator", ["answers, as to any", "caller it knows"])
d.line((145, 150), (145, 208)); d.line((815, 210), (815, 152))
d.line((270, 250), (688, 250)); d.text(480, 238, "direct link, when there is one", 13, INK, False, True)
for x, y in ((400, 330), (480, 380), (560, 330)): d.out.append(f'<circle cx="{x}" cy="{y}" r="17" fill="{BOX}" stroke="{DIM}" stroke-width="1.5"/>')
d.line((270, 310), (381, 328), red=False, dash=True); d.line((414, 340), (464, 371), red=False, dash=True); d.line((496, 371), (546, 340), red=False, dash=True); d.line((579, 328), (688, 310), red=False, dash=True)
d.text(480, 424, "else through other nodes, which see only sealed packets", 13, DIM, False, True); d.save()

d = Drawing("reflex", 960, 400, "From a sentence to a run: a model writes, a compiler checks, a machine runs")
for i, (t, l, red) in enumerate([("You ask", ["in plain words", "or write a flow", "yourself"], False), ("A model writes", ["one short flow,", "only calls to", "services"], False), ("Compiler checks", ["names, types,", "missing values,", "rights"], True), ("Reflex runs it", ["in parallel, with", "retries, every step", "in the log"], True)]):
    d.box(20 + i * 238, 60, 206, 124, t, l, red)
    if i: d.line((20 + i * 238 - 32, 122), (20 + i * 238 - 2, 122))
d.head(20, 20, "THE FIRST TIME")
d.line((599, 184), (599, 226), (361, 226), (361, 186), red=False); d.text(480, 246, "wrong? line, reason and fix go back", 13, DIM, False, True)
d.head(20, 280, "THE NEXT TIME"); d.box(20, 318, 206, 56, "You ask again"); d.box(258, 318, 444, 56, "The stored flow, with today's values"); d.box(734, 318, 206, 56, "Reflex runs it", (), True); d.line((226, 346), (256, 346)); d.line((702, 346), (732, 346)); d.save()

d = Drawing("schema", 960, 380, "One schema becomes types, client, tools, documentation and storage")
d.box(20, 110, 230, 150, "The schema", ["what there is", "what can be called", "who may call it", "what is stored"], True); d.box(320, 150, 170, 70, "hoschema", ["makes the rest"]); d.line((250, 185), (318, 185))
for i, (a, b) in enumerate([("Types and ids", "the same in Rust and Blood"), ("Client", "for windows and services"), ("Rows in SQLite", "get, set, find, export"), ("Tools for agents", "MCP, by the router"), ("Documentation", "OpenRPC, and pages")]):
    d.box(570, 16 + i * 71, 370, 60, a, [b]); d.line((490, 185), (530, 185), (530, 46 + i * 71), (568, 46 + i * 71), red=False)
d.head(20, 300, "YOU WRITE"); d.text(20, 350, "what the methods do, and nothing else", 14, INK); d.save()

d = Drawing("gate", 960, 440, "The questions of the gate, in order")
d.head(20, 16, "THE MODEL ASKS FOR A CALL")
for i, (q, a, c) in enumerate([("Is the employee at work, and inside the limits?", "no: refused", RED), ("Is it a method that no agent ever gets?", "yes: refused", RED), ("Does a right name this method, and does it fit?", "no: refused", RED), ("Did it read something from outside?", "yes: a person decides", "#f0b54a"), ("Is it trusted to do this alone?", "no: a person decides", "#f0b54a")]):
    y = 56 + i * 64; d.box(20, y, 520, 44, q); d.line((280, y + 44), (280, y + 62)); d.line((540, y + 22), (618, y + 22), red=False); d.out.append(f'<rect x="620" y="{y}" width="320" height="44" rx="6" fill="{BOX}" stroke="{c}" stroke-width="1.5"/>'); d.text(634, y + 27, a, 14, c)
d.box(20, 376, 520, 48, "Written in the log, called, and the answer written too", (), True); d.save()

d = Drawing("room", 960, 330, "What a command can reach in the room")
d.box(330, 40, 300, 240, "The room", ["any command, no question", "", "starts in 28 ms", "limits on memory, disk", "and time", "", "forty ways out tried:", "none works"], True)
d.box(20, 40, 240, 104, "Can be read", ["the system, compilers,", "the packages that the", "project names"]); d.box(20, 176, 240, 104, "Can be written", ["the work folder,", "an empty home,", "an empty /tmp"]); d.line((260, 92), (328, 92), red=False); d.line((330, 228), (262, 228), red=False)
d.box(700, 40, 240, 240, "Is not there", ["your home", "your keys", "sockets of services", "the network", "other projects", "other apps"]); d.out.append(f'<path d="M650 145l30 30M680 145l-30 30" stroke="{RED}" stroke-width="4"/>'); d.save()

d = Drawing("groups", 960, 380, "Members of a group compare what they have and fetch what they lack")
import math
d.head(20, 20, "EACH MEMBER KEEPS A LIST")
for i, (n, l) in enumerate([("Ann", "Ann 1-214  Bob 1-87"), ("Bob", "Ann 1-210  Bob 1-87")]): d.box(20, 64 + i * 130, 330, 80, n, [l], i == 0)
d.line((185, 144), (185, 192)); d.text(200, 174, "gives 211 to 214", 13, INK); d.text(20, 320, "So a message that is missing"); d.text(20, 342, "can be named and fetched.")
c = [(680 + 135 * math.sin(k * math.pi / 3.5), 195 - 135 * math.cos(k * math.pi / 3.5)) for k in range(7)]
def link(a, b, **k):
    (x, y), (u, v) = c[a], c[b]; n = math.hypot(u - x, v - y); d.line((round(x + (u - x) * 26 / n), round(y + (v - y) * 26 / n)), (round(u - (u - x) * 28 / n), round(v - (v - y) * 28 / n)), **k)
link(0, 2); link(0, 5)
for a, b in ((2, 3), (2, 1), (5, 4), (5, 6)): link(a, b, red=False, dash=True)
for k, (x, y) in enumerate(c): d.out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="23" fill="{BOX}" stroke="{RED if k in (0, 2, 5) else DIM}" stroke-width="2"/>'); d.text(round(x), round(y) + 5, "ABCDEFG"[k], 15, INK, True, True)
d.text(680, 366, "red: three copies, now it is safe", 13, DIM, False, True); d.save()

d = Drawing("window", 960, 330, "A window that draws on the graphics card, or in memory for a test")
d.box(20, 60, 250, 150, "State and draw", ["what the window knows", "draw makes the picture", "a message changes it"], True)
d.box(380, 30, 250, 90, "The graphics card", ["for you, on the screen"]); d.box(380, 170, 250, 90, "Memory", ["for a test or an agent,", "without a screen"])
d.line((270, 110), (324, 110), (324, 75), (378, 75)); d.line((270, 160), (324, 160), (324, 215), (378, 215))
d.box(710, 145, 230, 140, "Can do", ["read every element", "click and type", "take a picture", "check the layout"]); d.line((630, 215), (708, 215)); d.text(20, 304, "Nearly every picture of a window on this site was made in memory."); d.save()

d = Drawing("web", 960, 330, "How this page came to you")
for i, (t, l, r) in enumerate([("Your browser", ["https"], False), ("Blood proxy", ["https, and finds the", "door of this name"], True), ("Two routers", ["of two accounts,", "each with a key"], False), ("This site", ["one Blood app,", "no HTTP inside"], True)]):
    d.box(20 + i * 245, 70, 185, 110, t, l, r)
    if i: d.line((20 + i * 245 - 60, 125), (20 + i * 245 - 2, 125))
d.head(20, 20, "HOW THIS PAGE CAME TO YOU"); d.text(20, 232, "The app that made this page has one Unix socket and opens no port."); d.text(20, 254, "It reads nothing from the disk: every page was made when it started."); d.save()

d = Drawing("foundry", 960, 400, "Three Heroes that each hold the whole repository")
for x, y, n, t in [(20, 30, "Your Hero", "at home"), (650, 30, "A friend", "another country"), (335, 250, "The office", "off since Friday")]:
    d.box(x, y, 290, 116, n, [t, "code, history, issues,", "board: all of it"], n == "Your Hero")
d.line((310, 75), (648, 75)); d.line((650, 105), (312, 105)); d.text(480, 62, "over Mycelium, key to key", 13, INK, False, True)
d.line((165, 146), (165, 308), (333, 308), red=False, dash=True); d.line((795, 146), (795, 308), (627, 308), red=False, dash=True)
d.text(480, 390, "when it is back, it gets what it missed from whoever is there", 13, DIM, False, True); d.save()

d = Drawing("mycelium", 960, 470, "Two machines reach each other by the address of their key, over a node in between")
d.head(20, 20, "YOUR LAPTOP, ON A TRAIN"); d.head(660, 20, "YOUR SERVER, AT HOME")
d.box(20, 56, 280, 84, "Any app", ["ssh, a browser, a game,", "or one of ours"]); d.box(660, 56, 280, 84, "Any app", ["a database, a web page,", "or one of ours"])
d.box(20, 186, 280, 126, "hmycelium", ["address from its key:", "4c2:91f:7a0:...", "seals each packet"], True); d.box(660, 186, 280, 126, "hmycelium", ["address from its key:", "5e1:3d8:b44:...", "opens each packet"], True)
d.line((160, 140), (160, 184)); d.line((800, 186), (800, 142))
d.line((300, 226), (658, 226)); d.text(480, 214, "directly, when that is possible", 13, INK, False, True)
d.box(370, 330, 220, 84, "A node between", ["passes on what it", "cannot read"]); d.line((160, 312), (160, 372), (368, 372), red=False, dash=True); d.line((590, 372), (800, 372), (800, 314), red=False, dash=True)
d.text(480, 450, "no company, no list of who is who, no address that somebody hands out", 13, DIM, False, True); d.save()

d = Drawing("db", 960, 420, "Apps reach one database in three ways, and it keeps rows on disk")
d.head(20, 20, "WHO ASKS"); d.box(20, 54, 280, 84, "Our own services", ["binary calls on a socket"]); d.box(340, 54, 280, 84, "Agents and other Heroes", ["through the router"]); d.box(660, 54, 280, 84, "Apps that know Redis", ["the same words as always"])
d.box(20, 190, 920, 76, "hdb", ["one app, 129 methods, up to 1,000 databases"], True)
for x in (160, 480, 800): d.line((x, 138), (x, 188))
for i, (a, b) in enumerate([("Keys", "text, lists, streams"), ("Graph", "things and their links"), ("Ontology", "what may be linked"), ("Vectors", "what looks alike")]): d.box(20 + i * 233, 320, 221, 76, a, [b]); d.line((130 + i * 233, 266), (130 + i * 233, 318))
d.save()

d = Drawing("sal", 960, 420, "A service asks hsal for work on the machine, and hsal checks it first")
d.head(20, 20, "WHO ASKS"); d.box(20, 54, 250, 84, "A service", ["unpack this archive"]); d.box(20, 166, 250, 84, "An agent", ["is this port free?"]); d.box(20, 278, 250, 84, "You", ["what fills my disk?"])
d.box(350, 120, 260, 176, "hsal", ["who asks?", "may they touch this path?", "do it, without a shell", "keep the log and the result"], True)
for y in (96, 208, 320): d.line((270, y), (310, y), (310, 208), (348, 208))
d.head(690, 20, "THE MACHINE")
for i, (a, b) in enumerate([("Files and archives", "26 + 5 methods"), ("Programs and network", "commands, ports, names"), ("Containers", "69 methods"), ("Git", "98 methods")]): d.box(690, 54 + i * 88, 250, 74, a, [b]); d.line((610, 208), (650, 208), (650, 91 + i * 88), (688, 91 + i * 88))
d.save()

d = Drawing("communicator", 960, 480, "Four windows use one service, which talks to other Heroes today and to mail, Gmail, Telegram and WhatsApp soon")
d.head(20, 20, "YOUR WINDOWS")
for i, (a, b) in enumerate([("hmail", "letters"), ("hchat", "messages, groups"), ("hcal", "your days"), ("hcontacts", "your people")]): d.box(20 + i * 233, 54, 221, 72, a, [b]); d.line((130 + i * 233, 126), (130 + i * 233, 178))
d.box(20, 180, 920, 92, "hcommunicator", ["keeps all of it on your Hero, decides who may reach you, and tries again when somebody is off"], True)
d.head(20, 326, "TODAY"); d.box(20, 360, 280, 84, "Other Heroes", ["straight to them,", "nobody in the middle"]); d.line((160, 272), (160, 324))
d.head(350, 326, "COMING SOON")
for i, a in enumerate(["Mail", "Gmail", "Telegram", "WhatsApp"]): d.box(350 + i * 150, 360, 140, 84, a, ["soon"]); d.line((475 + i * 150, 272), (475 + i * 150, 358), red=False, dash=True)
d.save()

d = Drawing("indexer", 960, 380, "Texts go in, the indexer keeps a list of every word, and a question finds the right texts")
d.head(20, 20, "WHAT GOES IN"); d.box(20, 54, 250, 74, "Letters", ["who, when, what"]); d.box(20, 142, 250, 74, "Pages of a book", ["title and text"]); d.box(20, 230, 250, 74, "Anything with words", ["you say which fields"])
d.box(355, 110, 250, 138, "The index", ["every word, and", "where it stands,", "as at the end of a book"], True)
for y in (91, 179, 267): d.line((270, y), (312, y), (312, 179), (353, 179))
d.head(690, 20, "WHAT YOU ASK"); d.box(690, 54, 250, 74, "words", ["the best text first"]); d.box(690, 142, 250, 74, '"a whole phrase"', ["in that order"]); d.box(690, 230, 250, 74, "wrods", ["with a mistake in it"])
for y in (91, 179, 267): d.line((688, y), (650, y), (650, 200), (607, 200)) if y != 179 else d.line((688, 179), (650, 179), (650, 200), (607, 200))
d.text(20, 350, "A computer that reads every page for each question is slow. One that looks in the index is not."); d.save()

d = Drawing("embedder", 960, 400, "A text becomes a row of numbers, and texts that mean the same get rows that are close")
d.head(20, 20, "A TEXT"); d.box(20, 54, 230, 74, "a warm coat", ["for the winter"]); d.box(20, 146, 230, 74, "a parka", ["no word the same"]); d.box(20, 238, 230, 74, "a tax form", ["something else"])
d.box(330, 110, 240, 146, "The embedder", ["a model on your own", "machine makes numbers", "from what it means"], True)
for y in (91, 183, 275): d.line((250, y), (290, y), (290, 183), (328, 183))
d.head(660, 20, "WHERE IT LANDS"); d.out.append(f'<rect x="660" y="54" width="280" height="258" rx="6" fill="{BOX}" stroke="{EDGE}" stroke-width="1.5"/>')
d.line((570, 183), (658, 183))
for x, y, t in ((720, 110, "a warm coat"), (752, 146, "a parka"), (790, 272, "a tax form")): d.out.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{RED}"/>'); d.text(x + 16, y + 5, t, 13, INK)
d.text(20, 366, "Close together means: about the same thing. So a search finds what you meant, and not only what you typed."); d.save()

d = Drawing("acp", 960, 430, "Everything that wants an agent asks hacp, which starts the agents, watches them, and asks you")
d.head(20, 20, "WHO ASKS")
for i, (a, b) in enumerate([("A window", "you, with a question"), ("A flow", "every Monday"), ("Another Hero", "your laptop, far away")]): d.box(20, 54 + i * 112, 240, 78, a, [b]); d.line((260, 93 + i * 112), (300, 93 + i * 112), (300, 205), (338, 205))
d.box(340, 90, 270, 230, "hacp", ["starts it in one folder", "keeps what was said", "takes your keys out", "", "stops when it needs", "a yes, and asks you"], True)
d.head(690, 20, "THE AGENTS")
for i, a in enumerate(["Claude Code", "Codex", "Gemini", "Kimi", "hagent"]): d.box(690, 54 + i * 62, 250, 46, a); d.line((610, 205), (650, 205), (650, 77 + i * 62), (688, 77 + i * 62))
d.text(20, 408, "They all speak one language: the Agent Client Protocol."); d.save()

d = Drawing("aibroker", 960, 430, "Apps ask the broker for a kind of model. It picks one at a seller, and writes down what it cost")
d.head(20, 20, "WHO ASKS")
for i, (a, b) in enumerate([("An app", '"fast, please"'), ("A colleague", "with a limit per day"), ("The Hero of a friend", "over our network")]): d.box(20, 54 + i * 112, 240, 78, a, [b]); d.line((260, 93 + i * 112), (300, 93 + i * 112), (300, 205), (338, 205))
d.box(340, 90, 270, 230, "haibroker", ["who may ask, and how much?", "which model is right?", "is that seller up?", "", "writes down the cost, to a", "billionth of a dollar"], True)
d.head(690, 20, "WHO ANSWERS")
for i, a in reversed(list(enumerate(["Anthropic", "Google", "OpenRouter", "Any that speaks OpenAI", "Another broker"]))): d.box(690, 54 + i * 62, 250, 46, a); d.line((610, 205), (650, 205), (650, 77 + i * 62), (688, 77 + i * 62), red=i == 0, dash=i > 0)
d.text(20, 408, "When the first does not answer, the next one gets the question."); d.save()

d = Drawing("ledger", 960, 440, "A signed call goes to a few writers that were drawn by lot. They agree on its place, and every Hero writes the same line")
d.head(20, 20, "1. YOU SIGN"); d.box(20, 110, 200, 120, "A call", ["5 to Ann", "signed by you,", "in two ways"])
d.head(300, 20, "2. A FEW AGREE"); d.out.append(f'<rect x="300" y="60" width="260" height="220" rx="10" fill="none" stroke="{RED}" stroke-width="2"/>')
for i in range(6): d.box(318 + (i % 2) * 116, 78 + (i // 2) * 48, 108, 40, ["Hero 2", "Hero 5", "Hero 7", "Hero 9", "Hero 12", "Hero 17"][i])
d.text(318, 246, "drawn by lot, and soon", 13); d.text(318, 266, "others have their turn", 13)
d.line((220, 170), (298, 170)); d.line((560, 170), (638, 170))
d.head(640, 20, "3. ALL HAVE THE SAME BOOK")
for i, n in enumerate(["Your Hero", "Ann's Hero", "Every other one"]): d.box(640, 60 + i * 78, 300, 66, n, ["41  42  43: 5 to Ann"], i == 0)
d.text(20, 346, "To change a line, you would have to change it in every copy, and have the", 14, INK); d.text(20, 368, "signatures of more than two thirds of the writers of that moment.", 14, INK)
d.text(20, 408, "Ann does not have to trust you, and you do not have to trust a company."); d.save()

d = Drawing("script", 960, 360, "A script runs in an engine with a limit on steps and memory, and reaches only what the app gave it")
d.head(20, 20, "SOMEBODY WRITES"); d.box(20, 64, 240, 170, "A few lines", ["if it is Tuesday", "and above 50 euro", "then 10% less"])
d.box(350, 64, 260, 170, "The engine", ["counts each step", "counts the memory", "stops it at the limit", "says what was wrong"], True); d.line((260, 149), (348, 149))
d.head(700, 20, "WHAT IT REACHES"); d.box(700, 64, 240, 76, "What your app gave", ["this order, this price"], True); d.box(700, 158, 240, 76, "Nothing else", ["no files, no network"])
d.line((610, 102), (698, 102)); d.line((610, 196), (650, 196), red=False, dash=True); d.out.append(f'<path d="M662 184l24 24M686 184l-24 24" stroke="{RED}" stroke-width="4"/>')
d.text(20, 290, "Your app stays in charge. When the script goes wrong, only the script stops.", 14, INK); d.text(20, 326, "The engine is a library in Blood, without a piece of another language in it."); d.save()

for name in ("binary", "call"):  # drawn by hand
    (OUT / f"draw-{name}-light.svg").write_text(re.sub("#[0-9a-f]{6}", lambda m: LIGHT[m[0]], (OUT / f"draw-{name}.svg").read_text()))
