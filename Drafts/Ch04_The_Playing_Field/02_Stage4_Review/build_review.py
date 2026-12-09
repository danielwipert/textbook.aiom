#!/usr/bin/env python3
"""Assemble the Stage 4 second-model review package for Chapter 4.

Process v4, step 3 (Decision 77): ONE file carrying the instructions, the
output format and three documents (the chapter, the reference extract, the
Chapter 1 exemplar), read by a model that did not draft the chapter and
WITHOUT Claude's findings. Adapted from Chapter 3's build_review_v2.py.

prose_extract.py drops tables (fix-between-chapters list), so Tables 4.1 and
4.2 are patched in from the chapter's own HTML, at their captions.

Run from the repo root:
    python3 Drafts/Ch04_The_Playing_Field/02_Stage4_Review/build_review.py
"""
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
CH4 = ROOT / "Drafts/Ch04_The_Playing_Field/00_Stage0_Draft/AIOM_Ch04_draft.html"
CH1 = ROOT / "Drafts/Ch01_The_Category_Error/00_Stage0_Draft/AIOM_Ch01_redraft.html"
PLAN = ROOT / "Drafts/Ch04_The_Playing_Field/00_Stage0_Draft/AIOM_Ch04_Plan.md"
OUT = HERE / "AIOM_Ch04_Review_package.md"


def extract(path):
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "x.md"
        subprocess.run([sys.executable, str(ROOT / "prose_extract.py"), str(path),
                        "--out", str(out)], check=True, capture_output=True)
        return out.read_text(encoding="utf-8")


def cell(s):
    s = re.sub(r"<cite\b.*?</cite>", "", s, flags=re.S)
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s).strip()


def table_md(src, n):
    t = re.findall(r"<table\b.*?</table>", src, flags=re.S)[n]
    rows = []
    for tr in re.findall(r"<tr>(.*?)</tr>", t, flags=re.S):
        rows.append([cell(c) for c in re.findall(r"<t[hd]>(.*?)</t[hd]>", tr, flags=re.S)])
    md = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * len(rows[0])]
    md += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return "\n".join(md)


def chapter4():
    text = extract(CH4)
    src = CH4.read_text(encoding="utf-8")
    for n, cap in enumerate(["Table 4.1. The opening case, event by event.",
                             "Table 4.2. The stylized subscriber base."]):
        assert text.count(cap) == 1, f"{cap} not found once"
        i = text.index(cap)
        text = text[:i] + table_md(src, n) + "\n\n" + text[i:]
    return text


def lines(path, start, stop):
    """Lines from the first starting with `start` up to (not including) `stop`."""
    src = path.read_text(encoding="utf-8").split("\n")
    a = next(k for k, l in enumerate(src) if l.startswith(start))
    b = next(k for k in range(a + 1, len(src)) if src[k].startswith(stop))
    return "\n".join(src[a:b]).rstrip()


def numbered_after(path, prefix):
    src = path.read_text(encoding="utf-8").split("\n")
    line = next(l for l in src if l.startswith(prefix))
    return re.sub(r"\s*Reworded by Decision 93\.?\s*$", "", line[3:])


def reference():
    std = ROOT / "AIOM_Prose_Standard_v2.0.md"
    parts = [
        "# Chapter 4 review: reference extract",
        "",
        "Everything the reviewer grades against, extracted verbatim from the book's "
        "planning documents.",
        "",
        "## 1. Part II and Chapter 4, from the structure document",
        "",
        lines(ROOT / "AIOM_Structure_v1.md", "### Part II:", "5. The Anatomy of Cost"),
        "",
        "## 2. Competency C5 and assessment 5, from the exit competencies",
        "",
        "Competency C5: " + numbered_after(ROOT / "AIOM_Exit_Competencies_v1.md", "5. Model the provider"),
        "",
        "Assessment 5: " + numbered_after(ROOT / "AIOM_Exit_Competencies_v1.md", "5. Stylized provider"),
        "",
        "## 3. The approved chapter plan, with the author's rulings",
        "",
        lines(PLAN, "## The chapter in one line", "## Sources, one per intended claim"),
        "",
        lines(PLAN, "## Rulings at sitting 1", "Plan approval as a whole"),
        "",
        "## 4. The author's style governance, which leads the prose standard",
        "",
        lines(std, "### Governing House Style", "---"),
        "",
        "## 5. The seven craft criteria, from the prose standard",
        "",
        lines(std, "## 26.", "## 27."),
        "",
        "## 6. Openings, cases and dated boxes, from the prose standard",
        "",
        lines(std, "## 33.", "## Changelog"),
    ]
    return "\n".join(parts)

HEAD = """# Review package: Chapter 4, "The Playing Field"

This is ONE self-contained file. Everything you need is inside it: your
instructions, the required output format, and all the material to review. Do not
ask for other files. Read the whole file before you begin.

---

## PART 1. Your task

You are reviewing one chapter of an academic textbook for business graduate
students, titled *AI Operations Management*. Chapter 4 opens Part II, the science
layer. It looks at AI from the provider's side: why a provider selling a flat
price against a cost that moves with use has an economic basis for meters, plan
tiers, limits, priority and allocation.

This file contains three documents, each between clear BEGIN and END markers in
Part 3 below:

- **Document 1: Chapter 4, the text under review.**
- **Document 2: the reference extract.** What the chapter is meant to do (its
  structure entry, its competency and assessment, its approved plan with the
  author's rulings), the author's style governance, the seven craft criteria C1
  to C7, and the rules for opening cases and dated boxes.
- **Document 3: Chapter 1 of the same book**, locked and published. It is the
  exemplar the craft standard was measured from. Calibrate against Chapter 1,
  not against how closely Chapter 4 resembles itself.

### Five warnings

1. **Sourcing is out of bounds.** Whether any figure or fact is true is checked
   separately, later, against the sources. You may still flag a sentence that
   makes an empirical claim with no visible support.
2. **The theorem panel is fixed.** Theorem 3 (THM-007) renders a formal statement
   from the book's registry and may not be reworded. Judge the prose around it.
3. **Some choices are ruled, not open.** The author ruled that the chapter does
   NOT rank the instruments or predict the order in which providers adopt them;
   do not recommend adding a ranking. Outcome pricing is deliberately placed
   after the theorem's list and marked as going beyond it. The worked figures in
   Section 4.2, Figure 4.1, Table 4.2 and the problems are constructed and
   labelled as such.
4. **Dated boxes are deliberate.** Perishable reporting (company names, dates,
   figures) is kept in the opening case and in dated boxes so that the body prose
   stays timeless. Judge whether each box earns its place and follows the rules
   in Document 2, section 6, not whether the body should carry its facts.
5. **"No findings" is not an answer.** A review that says the chapter meets the
   criteria with no findings will be discarded as confirmatory.

### How to review

Review in three separate sections. In every section, do not report whether
something is met. Quote the WEAKEST evidence, say precisely what is wrong, and
say whether it is a defect, a deliberate choice serving something else, or noise.

**Section A, structure.** Does every slot serve the chapter's stated purpose?
Is competency C5 DELIVERED, meaning a reader could perform assessment 5 after
this chapter, unaided, on a provider episode the book has not worked? Does each
dated box show its function, or only sit beside it? Does the chapter front-run
anything a later chapter is meant to develop (the buyer's response belongs to
Chapters 7, 8, 11 and 14)? Does anything in the plan go missing, and does
anything appear that the plan does not call for?

**Section B, teaching.** Where would a sceptical, busy MBA-level reader stall,
lose the thread, or stop believing the argument? Judge clarity, pacing,
cognitive load, example fitness, and transitions. Judge the opening case and the
dated boxes against Document 2, section 6: does every cluster of facts say what
it shows, and are the stakes clear by the end of the second paragraph? Name the
single paragraph you would cut first and the single place most in need of a
concrete example.

**Section C, voice and craft.** One finding per criterion, C1 to C7, quoting the
weakest passage by section and the strongest, so your calibration is visible.
Then one finding on the narrative overlay (Document 2, section 4): quote the
flourish that most fails its practical test, and the one that best passes it.

---

## PART 2. Required output format

Reply in Markdown, using exactly this structure and nothing else. No preamble.

```
# Second-model review: Chapter 4

## Section A: Structure
## Section B: Teaching
## Section C: Voice and craft

## Findings

| ID | Sec | Where (section heading) | Quote (exact, under 30 words) | What is wrong | Type | Severity | Suggested fix |
|---|---|---|---|---|---|---|---|
| S-1 | A | ... | "..." | ... | defect | high | ... |

## Fix first
1. S-n: one line on why
2. S-n: ...
3. S-n: ...
```

Rules for the table:

- **ID**: S-1, S-2, and so on, numbered across all three sections.
- **Sec**: A, B or C. For Section C, start the "What is wrong" cell with the
  criterion (C1 to C7, or "Overlay"). Give every criterion at least one row.
- **Quote**: copied exactly from Document 1, so the author can find it.
- **Type**: one of `defect`, `deliberate`, `noise`.
- **Severity**: one of `high`, `medium`, `low`.
- Under each Section heading, write at most five sentences of overall judgment.
  The findings themselves go only in the table.
- Do not use em dashes or en dashes anywhere in your reply.

---

## PART 3. The material
"""

def main():
    body = [HEAD,
            "<<<<< BEGIN DOCUMENT 1: CHAPTER 4, UNDER REVIEW >>>>>", "",
            chapter4().strip(), "",
            "<<<<< END DOCUMENT 1 >>>>>", "",
            "<<<<< BEGIN DOCUMENT 2: REFERENCE EXTRACT >>>>>", "",
            reference(), "",
            "<<<<< END DOCUMENT 2 >>>>>", "",
            "<<<<< BEGIN DOCUMENT 3: CHAPTER 1, THE EXEMPLAR >>>>>", "",
            extract(CH1).strip(), "",
            "<<<<< END DOCUMENT 3 >>>>>", ""]
    text = "\n".join(body)
    for bad in ("—", "–"):
        assert bad not in text, f"a dash U+{ord(bad):04X} in the package"
    assert "Claude" not in text.split("## PART 3.")[0], "Claude named in the instructions"
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT.name}: {len(text.split())} words")


if __name__ == "__main__":
    main()
