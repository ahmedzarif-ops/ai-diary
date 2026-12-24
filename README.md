# AI Diary

"Claude searched, the search never ran, and Claude was told all is well."

That is one of the mistakes this tool looks for. Claude Code keeps a log of every chat on your computer. AI Diary reads those logs and shows what keeps going wrong, how often, and one thing to do about each.

![Example report, made-up data](example.png)

## The easy way: let Claude Code run it

1. Press the green **Code** button on this page, pick **Download ZIP** and open it. You get a folder named `ai-diary-main`.
2. Paste this into Claude Code:

   > In my Downloads folder there is a folder named ai-diary-main. Read the files in it and tell me if it is safe. If I say yes, copy it to my Claude Code skills folder and name it ai-diary.

3. Start a new chat and type: **show me my AI diary**. Claude Code may ask if it can run the file.

**You need Python 3.9 or newer, and you may have to install it.** Type `python3 --version` in a terminal to check. A new Mac may offer to install Apple's developer tools: that includes Python. Windows may open its Store. You can also get it from https://www.python.org/downloads/.

## Without the skill

1. Open the Terminal app. On a Mac: press Command and Space, type Terminal, press Enter.
2. Type `cd ` with a space after it, drag the `ai-diary-main` folder into the window, and press Enter.
3. Type this and press Enter:

    ```
    python3 -I ai_diary.py
    ```

On Windows, type `python -I ai_diary.py`. The `-I` is needed: it makes Python ignore any other code left in the folder.

| Add this | What it does |
| --- | --- |
| `--days 7` | Look back 7 days. The normal window is 30. |
| `--share` | Hide everything private, so you can post the result. |

## Use what it finds

Each mistake has a "Do this" line. Paste this into Claude Code, with the line after it: *Add this line to my CLAUDE.md:* Those are the notes Claude reads at the start of every chat. If you do not have the file yet, Claude makes it.

## What it looks for

1. Searches that never ran, while Claude was told all is well.
2. Files that were never opened, in the same silent way.
3. Commands where one step failed, but the whole command was marked as fine.
4. The same error coming back in 3 or more chats.
5. The same step run again with the same answer, with no change in between.
6. Sleeping and checking in a loop.
7. Files that are not there.
8. Tools or packages the computer could not find.
9. Steps blocked by a permission or a rule.

It shows up to 5, biggest first. Each one happened at least 3 times. If it finds none, it says so.

## Why a search never runs

Your computer reads signs like `*` before the search starts. If nothing fits, it cancels the search. There are two kinds, and they need **opposite** fixes:

| What Claude typed | What to do |
| --- | --- |
| A filter: `--include=*.md` | Put quotes around it: `--include="*.md"` |
| A list of files: `docs/*.txt` | **No quotes**, or those files are skipped. Search the folder: `find -L docs/ -name "*.txt" -exec grep -Hn "word" {} +` |

For folders like `*/tools`, search from the folder above: `grep -rn "word" .` and do not hide errors. A name like `app/[slug]/page.tsx` needs quotes. The report says which kind it is.

This happens in zsh, the normal shell on a Mac. In bash you will mostly see the other mistakes.

## Is it safe?

- It only reads. It saves no files, changes none, and never goes online.
- **It does not print your words.** Examples are rebuilt from a list of common words. Everything else becomes (text), (file), (folder) or "...".
- Without `--share` it can show the name of a missing tool or package, even a private one. With `--share` it shows only well-known names, like ffmpeg.
- Text inside your logs is never followed or run. Errors show only in our own words.
- The prompt at the end is made of fixed sentences and counts, and it tells Claude to ask you first.
- It skips links, pipes, files over 2 GB, lines over 16 MB and damaged lines, and tells you how many.
- It stops reading after about 45 seconds and tells you if some logs were left out.

It is one file you can read first.

## Good to know

- **An error in a log is not proof.** It can be a quote, or a log someone opened. The tool counts a failed command only when the command itself holds the step the error is about. So it can miss some.
- **"Looks like" means a good guess.** Sleeping and repeating are sometimes the right thing to do. The hours hold the waits and the steps around them.
- **Not counted as mistakes:** failing tests, quick checks (such as `ffmpeg -version`, or a step with `|| echo no` after it), and steps you stopped yourself.
- **Counted, but it can be fine:** a script that meets an error, prints it, and goes on. The log looks the same as a real crash.
- Each step counts once, even when a chat was copied, and in one place only. Subagents count under the chat that started them.
- It only sees Claude Code on this computer. Claude Code deletes logs after 30 days unless you change that.

## Check it yourself

    python3 -m unittest discover -s tests

The tests use made-up logs only.

MIT License. Made by Your Growth System.
