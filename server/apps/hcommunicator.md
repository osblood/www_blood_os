title: One place for every message.
line: The service behind mail, chat, calendar and contacts. It talks to other Heroes today. Internet mail, Gmail, Telegram and WhatsApp are coming soon.
shot: draw-communicator.svg
alt: Four windows use one service, which reaches other Heroes today, and mail, Gmail, Telegram and WhatsApp soon
tech: network,schema
---
## You do not see it, and it does the work

[hmail](/apps/hmail/), [hchat](/apps/hchat/), [hcal](/apps/hcal/) and [hcontacts](/apps/hcontacts/) are windows. You can close them. `hcommunicator` stays, on your Hero, and does the rest:

- **It keeps everything** in one place, on your own disk: letters, messages, events and people.
- **It brings what you write** to the Hero of the other one. There is no company in between.
- **It tries again.** When somebody is off, it goes on for seven days, and tells you how it stands.
- **It guards the door.** Who are you, and what may you do here? It asks that for each call.
- **It keeps groups the same** for all members.

A person is one person for all four windows. Let Ann in once, and she can write, mail and invite you.

## Coming soon: the people without a Hero

Most of your friends do not have a Hero. So this service will also talk to where they are now:

| | |
|---|---|
| **Internet mail** | any address, with the mailbox that you have |
| **[Gmail](https://publisher.twin.tf/osblood/gmail/)** | your letters from Google, in `hmail` |
| **[Telegram](https://publisher.twin.tf/osblood/telegram/)** | your chats, in `hchat` |
| **[WhatsApp](https://publisher.twin.tf/osblood/whatsapp/)** | your chats, in `hchat` |

**You cannot use these four yet.** The links go to their manuals, which say what there is so far. Gmail and Telegram are written in Blood and pass their tests, and must still be tried with real accounts. WhatsApp and other mail still have to be brought over from our older service in Rust.

And to be honest about it: what you send through Gmail, Telegram or WhatsApp goes through those companies, as it does now. Only from Hero to Hero is there nobody in the middle.

## For apps and agents

All that the windows do is a call that others can make too. So an agent can read your mail and write a draft, when you allow it. An app knows within a second that something changed.

## What to know first

- It was tried between Heroes on one machine and in containers, and not between two machines far apart.
- Your router and that of the other one can read what passes through them.
- A Hero that does not answer can hold up the others for eight seconds.
