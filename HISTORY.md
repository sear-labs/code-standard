# History behind the standard

**This file is history, not rules.** Nothing here binds. The rules are in [`CLAUDE.md`](CLAUDE.md),
and where a story below is the reason for a rule, the rule keeps one clause of it. These passages
were moved out of `CLAUDE.md` verbatim on 2026-12-11, so that the standard carries its rules and
this file carries the incidents that produced them.

## Part 0: how this document reaches a project

Observed 2026-09-05: the maintainer's own working copy sat on a branch at 1,492 lines against
`main`'s 1,417, with a clean tree, presenting **75 lines of unadopted text as adopted.**

## Part 0: who decides visibility

(A session made a repo public early on 2026-10-01 after the release was approved. No harm was done,
but Jones wanted a say first.)

## Part 0: governance

> **This table lived for three days inside a subordinate document that pointed here for it.**
> A notebook retired its own rules on 2026-09-04 with a redirect line reading "where things go
> -> Standard, Part 0". It never arrived, and Part 0 stated the roles above without the routing
> below them - so the only written copy of the routing rule sat in the one document that says
> it is not the authority. Found 2026-09-07, which is the failure this Part exists to prevent,
> one level up.

> **The address is the repository, never a folder.** This instruction named a local path until
> 2026-09-06, by which time that folder had moved and the route to amending this document pointed
> at nothing. A path is true of one machine — the rule two sections above says exactly that, and
> this paragraph was its counter-example.

## Part 1, rule 6: tests exist and CI runs them

This rule was, until 2026-09-15, described here and shipped nowhere, and the result was measurable:
seven repositories migrated in one morning, each with a `tests/` directory holding a single
`.gitkeep` and no CI.

Measured 2026-09-24: one repository's `main` had failed on every run for fourteen days, and two
merges landed on it unnoticed. Every table matched; six figures differed only because a PNG drawn on
a Linux runner is never byte-identical to one drawn on a laptop.

From about 2026-12-07 the organisation's Actions minutes for private repositories were refused
("recent account payments have failed or your spending limit needs to be increased"), so every
private repository showed a red check on every push. On 2026-12-12 the PI decided the billing
would not be changed: private repositories check locally from a fresh clone, and public ones keep
CI, which GitHub provides free.

## Part 12: committing when you are not the only writer

Verified in a scratch repo 2026-09-02: with `a.txt` staged by a simulated other session,
`git add b.txt && git commit` committed *both*; `git commit -- b.txt` committed only `b.txt` and
left `a.txt` staged.

## Part 12: traps, each one a check that agreed with itself

Every entry below produced a confident wrong answer, and in each the tool reported success.

### `$?` after a command substitution is not the exit code you think

    printf '%-40s rc=%s\n' "$(basename "$m")" "$?"     # WRONG

Arguments expand left to right, so the command substitution runs first and `$?` reports
*its* status. This was used to verify four bare mirrors; all four reported `rc=0` and one
was actually `rc=128`, against a remote that had been deleted minutes earlier. It is the
same failure as piping into `head` and reading the pipeline's status, arriving by a
different route — and it is worse, because there is no pipe to notice.

**Capture the status into a variable on the very next line, before anything else runs.**

### `rm -rf` on a pinned directory partially succeeds

It removes every child, then fails on the directory itself. You get an error message *and*
an empty folder. Reading only the error concludes nothing happened; the contents are gone.
**Check what remains rather than reading the exit status.**

### A missing `.git/index` looks exactly like mass deletion

With no index, `git status` reports every path in `HEAD` as a staged deletion and every
path on disk as untracked — 1,530 deletions against 1,521 files present and untouched.
It reads as catastrophe and is nothing: `git reset` rebuilds the index from `HEAD` and
touches no file in the working tree.

**Do not "fix" it by committing.** That is the one action that makes the phantom deletions
real.

### "Not on `main`" is a claim about trees; content is a claim about blobs

An unreachable commit whose *tree* is absent from `main` has not necessarily lost anything.
The tree records an arrangement; the blobs are the bytes. Measured on six orphaned commits:
three had trees found nowhere on `main`, and **all three referenced zero blobs absent from
it** — the extra objects were the commit and tree containers, not content.

**Stop at the blob level, or the analysis manufactures alarm.** The same shape as comparing
an unpeeled tag ref: a difference at the wrong layer reads as a difference in substance.

### A backslash passes through more interpreters than you wrote

"Use raw strings" handles one layer, the language literal. A backslash in a command may also be
read by the tool call that carries it, the shell, a heredoc, `printf`, a regex (whose *pattern*
and *replacement* have different syntaxes, so `\1` in a replacement is a backreference), and a
JSON encoder. Each may consume a level, and most consumptions are legal: `\b` and `\f` became
control characters with no warning, and the one warning that fired named `\s`, **the survivor,
not the casualties.** The silent losses cluster where zero is the desired answer: `\+` in a
regex meant to prove absence matched nothing and reported success.

**Name every layer before writing the backslash, and check the parsed value, not the file.** A
JSON round-trip re-encodes a control character as the text `\b`, so a byte scan comes back clean
while the value is corrupt. To repair, build the character (`chr(92)`), write through a script
file rather than a heredoc, and assert the rewrite count after re-reading from disk, because a
repair that matched nothing reports success as well.

### A leading dot is not an extension separator

`os.path.splitext('.env')` returns `('.env', '')`, and `pathlib`'s `.suffix` agrees: to Python, a
name that *starts* with a dot has no extension. So a scan that selects by extension skips every
`.env` and reports clean, and a validator that types files by extension flags every
`_rels/.rels`, which its package format types by the text after the last dot. One call, one
silent miss, one false alarm. **Decide what "type" means for the consumer, write it once as a
function, and give its canary a dotfile.**
