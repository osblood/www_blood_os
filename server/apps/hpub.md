title: Your books on the web, always the last version.
line: It finds the books in your repositories, makes them, and serves them. You do nothing for it.
shot: pub-site.webp
alt: A page with four invented books, to read or as PDF
tech: web,storage
---
## Write, save, done

`hpub` looks through your repositories. A book whose text is newer than its page is made again. Somebody who reads it on a phone gets the new version, at the place where they were.

```bash
hpub list             # * is published, ! is older than its sources
hpub publish .        # the book in this folder
hpub schedule 5       # look for new versions every five minutes
```

## A shelf for each kind of reader

```pictures
pub-books.webp | Three sites with their addresses and readers | The app Publisher: which site shows which books, and to whom.
```

Choose some books, give the page a name, and say who may read: everybody, or people with a login. You can also send one person a link, with a last day on it, and see that it was read.

The page in the first picture was made by `hpub` and came through [hproxy](/programs/hproxy/). Two Blood programs, one website.
