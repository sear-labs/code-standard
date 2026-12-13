# Code and Teaching Standard

The engineering and teaching conventions for the SEAR Lab (Erick C. Jones Jr., IMSE, UT Arlington).

> ### New here? Start with this.
> **[GETTING-STARTED.md](GETTING-STARTED.md)** — your first week, in four actions. Naming a repo,
> creating it in the organisation, writing `.gitignore` before the first commit, and the Archetype
> A directory shape. Includes a prompt to paste into Claude Code and a by-hand equivalent.
> Read that before this document.

> ### New machine?
> **[NEW-MACHINE.md](NEW-MACHINE.md)** — a prompt to paste into Claude Code. It sets git's default
> branch, clones this repo, and adds the pointer to your global `CLAUDE.md` without overwriting it.

**This document is pointed at, never copied.** A project's own `CLAUDE.md` names this repository and
then adds only what is true of that project, under a heading `Part 11 — This project specifically`:

```
# <Project> conventions

The portable standard governs this repo. Read it before working here:
  https://github.com/sear-labs/code-standard    canonical - the same from any machine
  a local clone, if you have one                faster

# Part 11 - This project specifically
...archetype, data layout, known defects, exemptions...
```

**Read it first and last.** First because it decides how the work is done; last because a change you
are about to make may be one it already settles.

## Why pointing rather than copying

Copying is the obvious mechanism — Claude Code loads `CLAUDE.md` automatically and does not load
this repository, so a drop-in copy guarantees the rules arrive. Measured across two days in
September 2026, that guarantee cost more than it bought: one project's copy ran 46 lines behind,
another 28 behind *while appearing stamped with a source version*, and four scaffolding templates
carried not a stale copy but this document's **predecessor**, a whole generation behind. Nothing
reported any of it.

A pointer costs one deliberate read, cannot drift, and cannot be edited into a competing authority.

> **A subordinate document may point at this one. It may never restate it** — not a summary, not a
> quick-reference table. A partial restatement reads as complete and stops the search.

## What is here

| File | |
|---|---|
| `CLAUDE.md` | The standard: every rule that applies to every session. Read it; do not copy it. |
| `details/` | The rest of the standard, one module per condition. `CLAUDE.md` says when to read each, and quotes its boxed rules. |
| `gitignore-starter` | Rename to `.gitignore` and commit it **first**, before any other file. |
| `templates/` | Scaffolding that **is** copied — a licence-free smoke test, a CI workflow, the private-repository clean check, `CITATION.cff`, `DECISIONS.md`, the teaching pre-ship checklist and the teaching-code prompt. See [`templates/README.md`](templates/README.md) for why copying is right here and wrong for the document. |
| `HISTORY.md` | The incidents behind some of the rules. History, not rules; nothing in it binds. |
| `ci/` | The check that keeps `CLAUDE.md` and `details/` consistent, and the allowlist it reads. |

## What the check enforces

`.github/workflows/standard-check.yml` runs `ci/check_standard.py`, which needs only the Python
standard library, on every pull request and every push to `main`. It fails when:

- **Size:** `CLAUDE.md` is over 6,750 words. Part 0 and the script both state the number, and the
  check compares them. A later addition to the core removes as much as it adds.
- **Links:** a relative link or a named `details/` path does not resolve, or a `#anchor` is not a
  heading slug as GitHub makes it.
- **Coverage:** a module has no router entry in `CLAUDE.md`, or its "Read when" line differs from
  the router's.
- **Quotes:** a `> RULE:` quote in `CLAUDE.md` is not verbatim in its module, whitespace aside.
- **Rule language:** a module sentence using *never*, *must*, *always* or *do not* sits in a section
  the core does not quote, and `ci/rule-allowlist.txt` does not name that section with a reason.
- **Router:** a "Read when" condition holds a command, or *never*, *always* or *must*.
- **Templates:** a file in `templates/` cites a Part, a rule or a heading that does not exist, or
  carries a `> RULE:` quote that no longer matches the standard.
- **Cross-references:** a "Part N", "Part N, *Heading*" or "see *Heading*" names nothing.

Run it locally with `python ci/check_standard.py`. Each check prints how many items it read, so a
pass says what it covered.

**It blocks nothing until it is a required status check.** Only the owner can make it one, in the
branch protection for `main`, by requiring the `standard-check` status. Until then a red run is a
warning, and a pull request can still merge over it.

## The order that matters when starting a project

One of these cannot be undone, so the sequence is not cosmetic:

1. `git init`
2. `cp gitignore-starter .gitignore`, add anything project-specific
3. **`git check-ignore -v <each secret file>`** — verify the pattern matched; do not assume
4. `git add . && git status` — read the list before committing
5. First commit
6. `cp -r templates/tests templates/.github .` — then run them, then break something and watch
   them fail. [`templates/README.md`](templates/README.md) also lists the bring-up steps that are
   **not** files, and are skipped for that reason: topics, description, the name checked against
   the publication record.

**A credential in git history means rotating the credential, not amending the commit.** Everything
else in the standard is a preference you can revisit; this one is not.

## If you read only one section

**Part 4** — the boundary between the engineering half (Parts 1–2) and the teaching half (Part 3),
which contradict each other on purpose. Someone who reads only one half will confidently refactor
the other in the wrong direction.

## How to cite

```bibtex
@software{jones_code_teaching_standard,
  author  = {Jones, Jr., Erick C.},
  title   = {Code and Teaching Standard},
  url     = {https://github.com/sear-labs/code-standard},
  year    = {2026}
}
```

BibTeX reads a three-part name as `Last, Jr, First`, so the suffix goes in the middle field. Written
as `{Jones, Erick C., Jr.}` it parses the given name as the suffix.

MLA works-cited:

> Jones, Erick C., Jr. *Code and Teaching Standard*. 2026, github.com/sear-labs/code-standard.

See `CITATION.cff`. Licensed MIT — see `LICENSE`.
