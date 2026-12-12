# Part 2b module: folders that are not repos

*A module of the standard. [`CLAUDE.md`](../CLAUDE.md) holds every rule that applies to every
session, states this module's condition, and quotes its boxed rules. This file holds the rules for
that condition, with their reasons.*

**Read when** the folder is not a repository, syncs, or holds a repository with no remote.

---

## Part 2b — Folders that are not repos

Most project folders should never be repos. Proposal folders are Word, PDF and Excel; git stores
binaries badly and they bloat history permanently. They still need a shape.

### The organising rule

**Separate what ACCUMULATES from what PERSISTS.**

    00-ADMIN/           the folder's own metadata. Zero-prefixed so it sorts first.
    code/               PERSISTS  - scripts and models, subfoldered by variant
    reference/          PERSISTS  - source docs, specs, literature, mappings
    automation/         PERSISTS  - the things that run the above
    verification/       PERSISTS  - checks, and evidence they passed
    2025/  2026/        ACCUMULATES - runs, outputs and deliverables of that year
    design-history/     ACCUMULATES - superseded work, archived by year, not deleted

The test for any new item: **would you look for this by "when", or by "what"?** A 2025 simulation
run is found by when. The script that produced it is found by what. They go in different places even
though they were created the same afternoon.

### State where new work goes, or people will guess

A year folder and a function folder sitting at the same level is ambiguous the moment there is new
code: does it go in `code/` or in `2026/`? **Answer it in the folder's own README rather than leaving
it to instinct**, because two people will resolve it differently and both will be reasonable.

The answer that generalises: **code lives in `code/`, with the year in the
subfolder name** — `code/ret-2025/`, `code/treed-opt/`. The year folders hold outputs, never sources.

### `00-ADMIN/` earns the zero

It sorts above everything and holds what governs the folder: the README, the naming standard, the
inventory, the decisions log. Somebody arriving cold reads that first because it is first.

### When a folder becomes a repo

The line is the same granularity rule as Part 2: **a repo is a unit that is versioned, released and
cloned together.** Ask whether anyone would ever want this *without the rest of it*.

    Has code that runs, and someone might clone it          -> repo, archetype A
    Finished outputs - papers, posters, reports             -> stays a folder; deposit to Zenodo
    Active working files                                    -> stays a folder
    Binaries over 100 MB                                    -> can never be a repo; GitHub rejects them

A folder can contain a repo — `code/treed-opt/` may be its own repo inside a working folder that is
not. That is normal, and better than promoting the whole tree to satisfy one subdirectory.

### Git and syncing folders: four axes, decided separately

"Clone outside any syncing folder" answers the easy half. The hard half is the folder that
**must** stay synced — work product that belongs on institutional storage, or personal
material whose backup *is* the sync service. Deleting the sync is not available, so the
history has to move instead.

**Four** questions decide a folder's treatment, and they are independent. Conflating any two
produces a rule that contradicts itself:

    how sensitive is it?        ->  may reach a public host, or never
    is it actively developed?   ->  wants git, or does not
    is it in a syncing folder?  ->  .git via a pointer, or .git in place
    how many devices EDIT it?   ->  one writer, or many

**Sensitivity does not decide whether something has git. Activity does.** A private repo is
not made safe by being private, and a folder is not made unversionable by being sensitive.

**The fourth question is the one most easily skipped, and it can veto the other three.**
It is not "how many devices sync it" — everything synced reaches every device. It is how
many devices *record changes*. Ask it before reaching for the pointer treatment below,
because that treatment answers it with "one" whether or not one is the true answer.

#### When the answer is: no git at all

A folder edited from a phone, a tablet and several computers **cannot** take the pointer
treatment, and should not have git.

The reasoning is not that git is too heavy. It is that both available shapes fail. A `.git`
inside the syncing folder corrupts — that is the whole premise of this section. A `.git`
behind a pointer works, but binds history to exactly one machine, so a change made anywhere
else cannot be recorded at all. For a folder whose purpose is capture from wherever the
thought happens, that converts a sync property into a single-device restriction and calls it
a safeguard.

**Use the sync service's own file versioning, and encode the update rule in the filename:**

    dated    YYYY-MM-DD[letter]-slug.md   append-only after a 3-day grace period. Then
                                          never rewritten; a correction is a new dated
                                          file citing the original.
    undated  <topic>.md                   living. Overwritten in place, because a stale
                                          current-state doc misleads, while a stale dated
                                          one is merely history.
    log      DECISIONS.md, in a repo      one file that grows. Every line is dated and is
                                          never rewritten; a correction is a new line. It
                                          carries no Verified line.

The presence or absence of a date **is** the update rule. Nothing enforces it, nothing can
fail to run, and it behaves identically on a phone. Archive a superseded summary by writing
the new one dated — not by deleting the old.

**A dated file may be revised in place for three days after the date in its name.** A note or
draft that is still being worked on should not become four files in one day. Once the three days
pass, it is append-only and a correction is a new dated file. The window runs from the date *in
the name*, not from when the file was created or last edited, so editing it cannot extend the
window. Where the folder has git, the history keeps each revision; where it has none, the sync
service's versioning does. **Two things never get the grace period:** raw captures (a `raw/`
folder is never edited at all), and anything a build reads as a frozen input.

> **Why (Jones, 2026-10-26, adopted for the standard 2026-11-06).** Two independent sightings:
> - The ideas corpus adopted this rule locally for its drafts and dated brief companions, which
>   were splitting into several files on the day they were written.
> - In claude-notes, `notes/2026-11-01-talk-intro-highlight-convention.md` gained four
>   "correction, later the same day" sections in one evening, each stacked under the claim it
>   overturned. A reader had to reach the bottom to learn the current rule.
>
> Append-only exists so that history is not lost. In the first days the history is the author
> still thinking, and git or sync versioning already keeps it.

**Append-only governs a file's claims, not its cross-references.** Once its grace period has passed, a dated file is never
rewritten to change what it said. Exactly one edit is permitted after that:

    > **SUPERSEDED by [YYYY-MM-DD[x]-slug](../...). <one sentence on what changed.>**

at the top, or under the heading of the one section that was overtaken. It asserts nothing
about the subject - it tells a reader who arrived at an old file that a newer one exists.
Without it, append-only guarantees that **the stalest document is the one a search finds
first.** The successor cites the predecessor in turn, so the relation survives either file
being read alone. **And the folder's index carries it**: a supersession that is not in the index has
not happened, because the index is the read path.

**An undated file's staleness is a mechanical check, not a stamp.** It carries a `Verified
<date>` line recording when its claims were last checked against reality - the one thing
version control cannot know - while its modified date comes from git and cannot drift. **It is
stale when modified is later than verified.** Measured across 16 such files on 2026-09-07:
five carried a verified date, one carried a date three months in the future, and three had
been modified days after the stamp they still displayed. **A stamp older than its own content
is worse than no stamp**, because it asserts a check that never covered the current text.

**The date goes inside the file and never in its name.** Presence or absence of a date in the
*name* is the entire discriminator above; a dated name on a living file inverts its rule.

**An undated file lives beside what it is about. The subject decides the home; the form does
not.** A folder of them belongs to its own subject - a notebook about tooling holds briefings
about tooling - and a briefing about a project lives in that project, however it is written.
Three forms share the one update rule:

    reference state    what is true now about a topic, read cold by someone with no context
    executable prompt  a job to hand over, with the decisions already made
    editorial          what a body of work concluded, what it is FOR, and what to carry into
      carry-forward    the next thing - argued, not summarised

**The third is the one that goes unwritten**, because it reads like conversation and so feels
already said. It is not a summary and not a status page, and it is usually the only place the
reason behind a decision survives once that decision's outputs are finished.

**There is no fifth location.** A file's location and name declare its update rule before
anyone opens it, and that is a precondition for writing one - not a description of where
things ended up. A document that fits none of these does not get a new folder: it gets
classified, or it is not written. **A folder accumulating documents belonging to none of them
is a defect in the taxonomy rather than a place** - either it earns an archetype in this Part
with its own stated update rule, or its contents are pushed down into what they describe and
it is retired. On 2026-09-07 one such folder held 209 MB and 88 documents with six of its
seven subfolders carrying no history at all, because every session that had something to write
and no legal place to put it wrote there.

This is weaker than git and the weakness should be stated plainly: no commits, no branches,
no `git log`, no atomic multi-file change. What it buys is that every device can write. For
raw capture — ideas, journals, notes — that trade is correct, and the convention above has
been running the `claude-notes` repo's own `notes/` versus `briefings/` split since
2026-09-03.

#### The pointer treatment

**Precondition: exactly one machine edits this worktree.** If that is not true, the previous
subsection applies instead. Everything below assumes a single writer and is unsafe advice
without it.

When the working tree must stay in a syncing folder and the repository is actively
developed, the history moves out and the tree stays:

    git init --separate-git-dir <dev-root>/gitdirs/<name>.git  <worktree>

This leaves a `.git` **file** in the worktree containing one line, `gitdir: <path>`. Git
follows it; the sync client sees a 50-byte text file instead of thousands of loose objects.

Three properties make this safe where a synced `.git` is not. The worktree syncs
continuously and is a normal set of files. The history is on one machine's local disk and is
never touched by two writers. And the pointer file itself syncs, so the arrangement is
*self-announcing* on every other machine rather than silent.

> **`--separate-git-dir` cannot cross a volume boundary.** It is implemented as a rename, so
> a worktree on one drive and a gitdir on another fails with `fatal: … Improper link`. The
> command still creates the pointer's *absence* rather than erroring cleanly, so a script
> that does not check will proceed against a repository it did not migrate. Across volumes:
> copy the `.git` directory, set `core.worktree` in the copy, verify `git --git-dir=… log`
> and `status` against the worktree, and only then remove the original and write the pointer
> by hand.

#### One machine owns the history, and says so

A synced worktree is visible from every machine on the account. **Exactly one machine holds
its gitdir.** The others are expected to fail.

That failure is the enforcement, and it is free: git reports
`fatal: not a git repository: <path>` naming a path that exists on one machine, and the
working tree is untouched. Nothing needs to detect the second machine or defend against it.

**Why one owner rather than two synced ones:** the working tree syncs continuously while
history syncs on whatever schedule the client chooses. Two machines each holding git means
the second sees the first's *committed* work as *uncommitted* changes, and can re-commit it
under its own authorship. That failure is silent, which makes it strictly worse than the
loud failure above.

**Every such worktree carries a `GIT-OWNER.md`** beside the pointer, naming the owning
machine, the gitdir path, and the fact that the error is deliberate. The pointer file does
not explain itself, and the obvious repair on a second machine — re-init, or create the
missing gitdir — is exactly the corruption the arrangement prevents.

##### A rule enforced by a failure needs the failure to explain itself

This is a general obligation, not a detail of this one file. **Any rule whose enforcement
mechanism is an error message will be reported as a bug by whoever meets the error without
knowing the rule** — and reported in good faith, because a red `fatal:` is what a fault
looks like.

Measured across the two-machine migration: the second machine met three pointer files that
failed exactly as designed, and correctly read them as intended behaviour, **because a
`GIT-OWNER.md` sat beside each one.** In the same pass it met four bare mirrors that also
failed exactly as designed — their sources having moved out of reach — with no equivalent
note beside them, and initially reported those as a finding. The difference between the two
readings was entirely the presence of the explainer.

So: where a design chooses a loud failure over a silent one — which this section
recommends twice — the explanation ships **next to the thing that fails**, in the place
someone lands when it does. Not in a decisions log, not in the standard, not in a chat.

**"Beside it" has to be defined for things with nowhere to put a file.** A synced worktree
has an obvious place; a **bare repository has no working tree at all**, so nothing can sit
next to it the way `GIT-OWNER.md` sits next to a pointer. Left unstated, the rule is
unimplementable in exactly the case that produced it — the four mirrors whose designed
failure was read as a finding are bare repos.

For a bare repository, "beside it" is one of:

    a README.md in the directory that CONTAINS the set    covers all of them at once, and is
                                                          where someone lands after an error
    git config --add <a note key> in the repo             travels with the repo itself, and
                                                          survives being moved

Prefer the containing directory's `README.md` when the repos share a fate, which they
usually do. **The obligation is that whoever meets the error finds the explanation without
already knowing the rule** — the medium is whatever satisfies that for the artifact at hand.

#### Backing up a repository that has no remote

A worktree that may never reach a host still needs a backup, and a live `.git` cannot be one:
a bare mirror on the same disk protects against nothing a copy would not, and a mirror in a
syncing folder is the original problem again.

**Use a dated `git bundle`.** A bundle is a single static file, written once and never
concurrently modified, so it is safe inside a syncing folder where a live `.git` is not.

    git -C <worktree> bundle create "<cloud>/<name>-$(date +%Y-%m-%d).bundle" --all
    git -C <worktree> bundle verify "<cloud>/<name>-$(date +%Y-%m-%d).bundle"

> **`bundle verify` needs a repository, and it is not the bundle.** Run without `-C`, from a
> directory that is not a repo — which is what a scheduled job does — it exits **1** with
> `error: need a repository to verify a bundle`, having verified nothing. A job that does not
> check the exit code then writes bundles forever and never verifies one, which is precisely
> the failure this paragraph exists to prevent. Point `-C` at the repository the bundle came
> from.

Three properties are load-bearing. `bundle create` never modifies the source repository.
**Verify immediately** — an unverified backup is a claim, not a measurement. And **date the
filename**, so a bad bundle cannot overwrite a good one.

A bare mirror whose `origin` is a local path is not a backup either way: it is a second copy
on the same disk whose link to the original breaks the moment the original moves or is
deleted, and it goes on reporting success until something asks it to fetch. It is also **not
safely disposable**, because nothing inside it says whether it is the last one.

Two symmetric errors follow, and a plan should say which it is avoiding: deleting a mirror
that turned out to be the only copy, and preserving one on the assumption it is, when the
content is reachable elsewhere.
