title: Write Markdown. Get a book.
line: One folder becomes a website, an ebook, a Word file and a PDF, with drawings and tables.
shot: docs-page.webp
alt: A page of our manual in the window of hdocs
tech: storage,windows
---
## Our manual is made with it

```bash
hdocs init my_book
hdocs build my_book -f ebook,pdf --open
hdocs_ui my_book
```

The last one opens the book in a window, with search, bookmarks and how far you read. The picture above is [our manual](https://publisher.twin.tf/v/msjq4bdn2lwvkuvwkcy4v6hewi/) in it.

```pictures
docs-results.webp | A chart in the manual | Charts, mind maps, boards and drawings are text in the page too.
```

## So fast that you forget it

```chart
title: Time to make our largest test book, in milliseconds. Lower is better.
row: Web page | 158 | 395
row: Ebook | 174 | 1256
row: PDF | 325 | 2771
row: Word | 1957 | 5749
```

A small book is a web page in 6 milliseconds. We made 239 books with the Rust program and with this one and compared the words, the headings, the links and the tables. In 213 books that both could make, the headings of the Word files were the same in all.

It took the place of the Rust program.

## It leaves your text alone

A build never changes a file of yours. And an ebook holds only the letters of a font that it uses, so it stays small.
