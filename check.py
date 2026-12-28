"""Compare a letter with the Bible text you copied.

1. Copy one chapter from your Bible site (Ctrl+C). Turn headings and footnotes off first if you can.
2. python check.py galatians.txt 3      (leave the chapter off for files without verse references)

Only the differences are printed. Layout, [brackets], ((notes)), list labels,
capitals and punctuation are ignored. Nothing is sent anywhere or saved.
"""
import difflib, re, sys, tkinter

LABEL = re.compile(r"^(?:\d+(?:\.\d+)?\.?|[a-z]\.\d*\.?|[IVXivx]+\.) +")
REF = re.compile(r"\s*\{(\d+):(\d+(?:-\d+)?)\}\s*$")


def words(text):
    text = text.replace("’", "'").replace("‘", "'").lower()
    found = re.findall(r"[a-z]+(?:'[a-z]+)*|\d[\d,]*", text)
    # numbers up to 176 in copied text are verse numbers, not words
    return [w for w in found if not (w.isdigit() and int(w) <= 176)]


def without_notes(line):
    out, depth, i = "", 0, 0
    while i < len(line):
        if depth or line.startswith("((", i):
            depth += (line[i] == "(") - (line[i] == ")")
        else:
            out += line[i]
        i += 1
    return out


def letter(path, chapter):
    out, where = [], []
    for n, line in enumerate(open(path, encoding="utf-8-sig"), 1):
        ref = REF.search(line)
        if chapter and not (ref and ref[1] == chapter):
            continue
        body = without_notes(REF.sub("", line)).strip()
        body = LABEL.sub("", body).replace("[", "").replace("]", "")
        found = words(body)
        out += found
        where += [f"{ref[1]}:{ref[2]} (line {n})" if ref else f"line {n}"] * len(found)
    return out, where


def clipboard():
    root = tkinter.Tk()
    root.withdraw()
    try:
        return root.clipboard_get()
    except tkinter.TclError:
        sys.exit("Copy the chapter's text first, then run this again.")
    finally:
        root.destroy()


def compare(mine, where, theirs):
    """Yield (place, words in the file, words in the copied text)."""
    for kind, a, b, c, d in difflib.SequenceMatcher(None, mine, theirs, False).get_opcodes():
        if kind != "equal":
            yield where[min(a, len(where) - 1)], " ".join(mine[a:b]), " ".join(theirs[c:d])


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    chapter = sys.argv[2] if len(sys.argv) == 3 else None
    mine, where = letter(sys.argv[1], chapter)
    if not mine:
        sys.exit(f"No lines found for chapter {chapter}. Does this file have verse references?")
    theirs = words(re.sub(r"\[[a-z\d]{1,2}\]|\(\w\)", " ", clipboard()))
    if not theirs:
        sys.exit("The clipboard has no words in it. Copy the chapter's text first.")
    found = list(compare(mine, where, theirs))
    for place, a, b in found:
        print(f"{place}\n    file:   {a or '(nothing)'}\n    copied: {b or '(nothing)'}")
    print(f"\n{len(found)} difference{'s' * (len(found) != 1)}. {len(mine)} words in the file, {len(theirs)} copied.")


if __name__ == "__main__":
    main()
