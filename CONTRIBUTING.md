# How to Help

Thank you for reading. Every mistake you find makes the book better.

## Change some words

1. Open the chapter in the `chapters` folder.
2. Click the pencil at the top right. GitHub makes your own copy.
3. Change the text.
4. Click **Commit changes**, then **Propose changes**, then **Create pull request**.
5. Say in one or two sentences what you changed and why.

The author, Sourav, reads every change. Nothing in the book changes before Sourav approves it.

## Tell us something

[Open an issue](../../issues/new/choose) and choose one of three forms:

- **I found a mistake**
- **I have an idea**
- **This is not clear**

For a large change, please open an issue first. Then we can agree before you do the work.

## How we write

- Short sentences and common words. If a special word is needed, explain it once and add it to appendix F.
- No question as a chapter name.
- Chapters 3 to 19 have three parts: **The idea**, **The benefits** and **How it is built**.
- A fact from outside needs a link to its source. A number that is only a guess must say so.
- Say what is not built or not measured yet.

## Make the PDF yourself

You need Python 3, pandoc, poppler and Google Chrome.

```
python3 tools/build.py            makes "Core Banking.pdf"
python3 tools/build.py figures    draws the pictures again
```

The pictures are drawn by `tools/figs.py`. Please don't change the PNG files by hand.

## Your rights

You keep the copyright of your work. You share it under the license of the book, [CC BY-SA 4.0](LICENSE). Your name goes into [THANKS.md](THANKS.md), unless you don't want that.
