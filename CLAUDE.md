# CODE AND TEACHING STANDARD

*Portable. Nothing below is specific to one course, language, library or project.*

**How to use this:** point at it; never copy it. A project's `CLAUDE.md` names this repository and
adds only its own Part 11 (see Part 0, *How this document reaches a project: it is pointed at,
never copied*).

---

## What each Part is for

Two standards live here and they are used differently. This is the map.

    ASKING "WHAT DO I ACTUALLY DO?"        start here
      Part 2b   a folder that is not a repo - how to shape it
      Part 2c   starting a project, and retiring one, and what each step creates
      Part 10   pointers to templates/: files and checklists written to be copied

    ASKING "IS THIS ALLOWED / IS THIS RIGHT?"
      Part 1    the invariant core - eight rules that apply to everything, plus naming
      Part 4    THE BOUNDARY - where the engineering and teaching halves contradict, and
                which one wins. If you read one section, read this one.
      Part 8    retired - each anti-pattern now sits with the rule it breaks

    ASKING "HOW DO I BUILD THIS PARTICULAR THING?"
      Part 2    archetypes - the shapes a repo takes. Reference, not a walkthrough.
      Part 3    Archetype T: code somebody learns from. Contradicts Part 1 on purpose.
      Part 5    shipping teaching material: licence, citation, DOI

    ASKING "HOW DO I KNOW IT IS TRUE?"
      Part 6    the bugs that produce plausible output, and how to catch them
      Part 7    auditing notebooks you did not write
      Part 12   working alongside other sessions, and verifying rather than assuming

    Part 9      working style
    Part 11     reserved for the project's own file - see "How this document reaches a project"

**Part 0 is about the document, not about the work.** If you are looking for a rule, you are
in the wrong section; use the map above. Read Part 0 when you want to change something here,
or when you need to know why it is one file.

---

## Part 0 — What this document is, and why it is one document

This merges two standards that are each correct and that **contradict each other
in two specific places**:

- **Engineering conventions** (Parts 1–2): how to build something reproducible.
- **Teaching code standard** (Part 3): how to write code somebody learns from.

They were previously separate files. That was the mistake. An assistant — or a
person — reading only the engineering half will "clean up" a teaching notebook in
exactly the wrong direction, and reading only the teaching half will ship research
code with no tests and unpinned dependencies. **Part 4 is the boundary between
them and is the most important section here.** If you read nothing else, read
Part 4.

### How this document reaches a project: it is pointed at, never copied

**There is one of this file.** It lives at `sear-labs/code-standard` and nowhere else. A project
does not hold a copy of it; a project holds a `CLAUDE.md` that *names* it and then adds what is
true of that project alone:

    # <Project> conventions

    The portable standard governs this repo. Read it before working here:
      https://github.com/sear-labs/code-standard    canonical - same from any machine
      a local clone, if you have one                faster; e.g. C:\Users\<you>\dev\repo\ops\code-standard

    # Part 11 - This project specifically
    ...archetype, data layout, known defects, exemptions...

**Read it first and last.** First, because the rules here decide how the work is done. Last,
because a change you are about to make may be one this document already settles.

**Lead with the URL, not with a path.** An absolute path is true of one machine and silently wrong
on every other, so it must never be the only pointer. The repository URL is the reference that
travels — to a laptop, to a collaborator, to a session running somewhere else. Name a local clone
as a convenience underneath it, never as the address.

**Clone outside any syncing folder.** On Windows, Known Folder Move redirects `Documents` and
`Desktop` into OneDrive, so a path beginning `Documents\` **is** a synced path while reading as a
safe default. A `.git` tree under a second syncing system is the hazard, and the example above used
to model exactly what it warns against.

**A clone can be clean and still wrong.** A working copy sitting on a feature branch reads exactly
like this document — same filename, same path, no warning — while serving text nobody has approved.
Observed 2026-09-05: a clean tree presenting **75 lines of unadopted text as adopted.**

So the branch is part of the address, and this is the same defect as `owner/repo` reading as a whole
URL when it is two-thirds of one:

    owner / repo / branch / path

`github/<owner>/<repo>/blob/<branch>/<path>` is **four** values. `owner/repo` reads as the whole
address and is two-thirds of one, which is why the branch stayed invisible in 45 files that were
otherwise correct. Same shape as the half-placeholder, one segment further right.

**Check the branch before you quote a clone**, and pull after. A convenience is only a convenience
while it matches; the moment it does not, it is an authority that disagrees with the authority.

#### Why a pointer and not a drop-in copy

Copying is the obvious mechanism — `CLAUDE.md` loads automatically and the standard does not, so a
copy guarantees the rules arrive. **Measured over two days, that guarantee cost more than it
bought.** One project's copy ran 46 lines behind; another ran 28 behind *while appearing stamped*;
four scaffolding templates carried not a stale copy but this document's **predecessor**, a whole
generation behind, and nothing reported any of it.

A pointer costs one deliberate read. It cannot drift, it cannot be edited into a competing
authority, and it needs no sync rule and no version stamp — both of which existed only to manage a
problem that copying creates.

> **A subordinate document may POINT at this one. It may never RESTATE it** — not a summary, not a
> quick-reference table, not “the short version for convenience.”

That rule is the load-bearing one. Every rule that went missing in two days went missing inside a
document that *summarised* this one instead of naming it, and **a partial restatement is worse than
no restatement, because it reads as complete and stops the search.**

**A shared document duplicated anywhere — a zip, a deck, a PDF, or another repo.** Every
copy drifts, and a copy inside a container cannot even be diffed, gitignored or checked by
CI, so it does not merely go stale: nothing can tell you that it has. **Ship a pointer to
the source.**

**The standard is this file and `details/`, one repository behind one gate.** A module is
part of the standard, not a subordinate document. Each rule has one home: this file holds every
rule that applies to every session, in full; a module holds the rules for its condition, with
their reasons. No module restates another. This file stays under 6,750 words; CI fails above it.
Raw base: `https://raw.githubusercontent.com/sear-labs/code-standard/main/details/`

**Read this file first and last, and a module whenever its condition holds.** Read the
module before you change, waive or argue with one of its rules, or apply a quoted rule to a case
it does not plainly cover. "Last" means this file and the modules the change touched. Name the
modules you read in your first report.

### Merge policy across the organization

**Read when** merge rights, visibility, collaborators or archive state change, or writing is about to be committed:
[`details/part-00-merge-policy.md`](details/part-00-merge-policy.md).

**That decision is Jones's, every time: ask before changing any repository's visibility**, in
either direction. Approving a Zenodo release is not approval to make the repo public at that
moment; they are separate steps. If the release route needs the repo public, that is the moment to
ask, not a reason to skip asking.

Headings there that other text cites:

- [*Contributions from outside the organisation are safe by construction*](details/part-00-merge-policy.md#contributions-from-outside-the-organisation-are-safe-by-construction)

> RULE: This document's own gate is the tightest in the org and **should not be copied everywhere by
> reflex.**

> RULE: Gate on **how much depends on a repo**, not on what kind of thing it is.

> RULE:
>
> | | What a bad merge reaches | Who merges |
> |---|---|---|
> | This standard | every project, forever | Jones only |
> | The teaching library | every course drawing on that topic, every year | Jones only |
> | A published paper repo | one frozen release, plus errata | Jones **and the coauthors** |
> | Active research | the work of everyone on that project | **the project team**, Jones included |

> RULE: **Jones can merge anywhere**

> RULE: **The teaching library sits beside this document, not below it.**

> RULE: TAs and students who teach **propose**; they do not merge.

> RULE: **If it consolidates observations about student work it is education-record adjacent**

> RULE: Keep it private, keep names and rosters out of it

> RULE: Merge it, then credit them in the release notes and `CITATION.cff`.

> RULE: **When a paper repo is genuinely finished, archive it.**

> RULE: **Keeping them in one repository forces the stricter rule onto both**

> RULE: Merge rights do not change either way: Jones only, on both.

> RULE: **GitHub holds code, data and analysis. Notes, outlines, briefs, presentations and drafts live in the lab Drive; the published paper is where the writing becomes public. Public by default otherwise: until the PI decides, keep data that can't be public and anything worth protecting off public hosts.**

> RULE: answered by **not adding them as collaborators**, never by tightening a branch rule.

> RULE: **Do not make a repo public to gain protection it does not need.**

> RULE: **The merge restriction is the gate — not the approval count.**

> RULE: **Approvals stay at zero; "somebody else read it" does not.**

> RULE: **a change is merged by someone other than its author**

> RULE: So the pull request is a **rate limiter and a record**, and the merge restriction is the
> authorisation.

### Setting up a new machine

Both steps, as a prompt to paste, are in [`NEW-MACHINE.md`](NEW-MACHINE.md).

### Governance: how this document changes

**It is the only document that binds.** Notes record reasoning, briefings stage text, project files
describe one project. None of them is authority, and none may override this file.

**Where a fact goes is decided by its scope, and the routing is this:**

    a fact about THE MACHINE     that machine's ~/.claude/CLAUDE.md
    a fact about ONE PROJECT     that project's CLAUDE.md Part 11, or its memory/
    a PORTABLE RULE              petition this document. Never write it elsewhere, and
                                 never write it twice.
    HISTORY and REASONING        a dated note

**Candidate rules wait in one queue, and every entry leaves it.** An inference that is not yet
a rule - something one session concluded that another should know, before anyone can say
whether it is portable - goes to a single global carry-forward file, reached by URL from each
machine's `~/.claude/CLAUDE.md` the way this document is. It is a queue and not a library:
every entry exits by being promoted here, pushed down into a project, or dropped as
not-a-pattern. **One file, not one per domain** - the floor of two independent sightings is
unreachable from inside a single domain, and per-domain carry-forward already exists as
`memory/`. An entry that will not exit is the signal that something is mis-filed.

**To amend it, petition — do not edit locally.** A session that hits something this document gets
wrong or fails to cover writes the proposed text out in full and opens it against
<https://github.com/sear-labs/code-standard> — as a pull request where it has access, or as a
dated note handed to Jones where it does not. Whoever merges checks it against what is already
recorded and commits it with provenance in the message. **Sessions do not amend their own working
copy of the standard.**

> **The address is the repository, never a folder.** This instruction named a local path until
> 2026-09-06, by which time that folder had moved and the route to amending this document pointed
> at nothing.

**The floor is two.** Petition once the same thing has been hit by two independent sessions, or
twice by one. Below that it is friction, not a pattern, and a standard that grows on first friction
grows by accretion. *(Set at two on 2026-09-04.)*

**The floor governs new rules, not corrections.** Two sightings are the bar for *adding* something.
A document that contradicts itself, or states a rule incompletely, is a **defect** — fix it on one
sighting. Requiring a second is how a known contradiction survives to be found twice.

**Nothing is adopted without Jones's explicit approval.** A peer session cannot authorise an
amendment, and neither can this document's own reasoning.

**Read access is public; write access is not.** Anyone, on any machine, reads this without a clone
or a token. Pushing is restricted to named collaborators. **That asymmetry is the control** —
everyone works from the same document and nobody edits it in passing.

**From outside, a pull request is the petition** — same floor, same approval, and it does not merge
itself. A PR is a proposal with a diff attached, not a change.

**Never edit a clone to fix a problem.** The edit survives until the next `git pull` and then
vanishes with nothing reporting the loss — the same failure as the drop-in copies this document
replaced, one level up.

A rule-language sentence in a module that no quote governs and the allowlist does not name is a
defect; CI fails on it.

---

## Part 1 — The invariant core

These apply to **every** project. If a suggestion conflicts with one of these,
the rule wins unless overridden explicitly.

1. **One command reproduces everything.** `make all`, `pytest`,
   `python scripts/run_all.py` — one documented entry point. If a clean clone
   can't reproduce the outputs, the repo is broken. Highest-value property here.

2. **Configuration lives outside code.** Parameters, paths, thresholds and
   credentials never hardcoded in a module. A scenario change is a config edit,
   never a code edit or a copy-pasted script. *(Part 4 carves out the exception.)*

3. **Dependencies are pinned with upper bounds.** `pandas>=2.0,<4`, not `pandas`.
   An unpinned dependency will one day install a major version with a changed API
   and either break or — worse — silently alter results. Record the interpreter
   version too, and make it match what actually ran.

   **A range is not a record.** `pandas>=2.0,<4` says what the code tolerates; it does not
   say what ran, and re-solving it next month installs something else. Ship both: the range,
   so a reader can install; and a resolved list — `pip freeze`, a lock file, whatever the
   tool produces — committed beside the results it produced. The interpreter version is
   already held to this standard in the sentence above; the libraries are the larger half of
   the same claim.

4. **Inputs are immutable.** Whatever comes from outside is read-only. No stage
   writes back to it. Fix the code and re-run; never lose the original.

5. **Generated files are gitignored — with deliberate, documented exceptions.**
   The exception worth making: commit final figures and results so a reader sees
   outputs without running anything. State it in the README so it reads as a
   choice, not an accident.

6. **Tests exist and run on a clean checkout.** At minimum a smoke test: does it run end to
   end, are the outputs sane. A clean checkout catches "works on my laptop", above all a file the
   code reads that was never committed.

   - **Public repositories:** CI runs the tests on every push.
   - **Private repositories:** no CI. Before a pull request is opened or updated, or a direct push
     to `main`, run the fast tests from a fresh clone with
     `templates/check-clean.sh`, and put its command and result in the pull request. It also
     lints; only errors new since the base branch turn it red.
   - Mark solver runs and long simulations `slow`; the clean check skips them. Heavy runs are
     recorded by their run logs (Part 2), not by this check.

   **`templates/` carries the smoke test, the workflow and the script, ready to copy.** **An empty
   `tests/` fails silently and reads as passing**, which is worse than no directory at all. If
   tests are genuinely deferred, ship one that skips with a reason.

   **A push is finished when its check has been read, not when `git push` returns.** On a public
   repository, read the CI run for the commit you pushed (`gh run watch <id> --exit-status`); on a
   private one, the clean check run before it. Never merge a pull request whose checks are red, still
   running, or not recorded. If `main` is already red, say so before adding to it: a change merged
   onto a red `main` has its own result hidden inside the old failure.

   **A check that is always red stops being read.** A private repository keeps its workflow manual
   (`workflow_dispatch` only), so a run that cannot start never shows as a red check.

   **Somebody has to look across the organisation:** a scheduled digest of every red `main`, failing
   pull request, and private pull request with no recorded check.

7. **The README says how to run it.** Install, run, expected inputs, expected
   outputs, what's deliberately committed, and who did what (see *Every repository
   says who did what*). Written for a stranger, or for you in eighteen months.

8. **Commits are meaningful; releases are tagged.** Messages describe *why*. Tag
   anything cited externally or handed to students, so ongoing development never
   invalidates a published result or a link someone is using.

**Never:** commit secrets, credentials, API keys, or unpublishable data.

> **Git history is permanent.** Deleting a file in a later commit does not remove
> it. Add `.env`, `*.lic`, `*_key*`, and data directories to `.gitignore` **before
> the first commit**, and *verify* — `git check-ignore -v <file>` — rather than
> assuming the pattern matched. A credential in history means rotating the
> credential, not amending the commit. This is the one mistake in this document
> that cannot be undone.

### Every repository says who did what

The README ends with a **Contributions** section.

- Each person, then their CRediT roles (ANSI/NISO Z39.104). Where two or more people share a
  role, give each one's degree: lead, equal or supporting. Elsewhere the degree is optional.
- `AI tools: <tool or model>[, …] — <what each did>; directed and reviewed by <surname>[, …].`
  Name every tool and every person. A version is the one used at the time, not kept current. An
  AI tool holds no CRediT role and is never an author.
- `Funding: <what the agreement allows to be named>`. Name only what the funder permits to be
  public; where it permits nothing, leave the line out. Licence terms are in `LICENSE` (Part 5);
  do not restate them.
- Name a student only here, with their agreement, and in `CITATION.cff` once the work is
  published; everywhere else, by role (credit module). Never give an ID number.
- For a paper, the venue's own contribution statement governs, and the README does not
  contradict it.
- The section does not change `CITATION.cff` (Part 5).
- A commit made with an AI tool keeps its `Co-Authored-By:` trailer. The trailer records that a
  tool assisted: provenance, not authorship. GitHub's display of it as a co-author does not make
  the tool one. Trailers miss AI-assisted code committed by hand, so the README line, not the
  trailers, is the project's statement.

CRediT's fourteen roles: Conceptualization; Methodology; Software; Validation; Formal analysis;
Investigation; Resources; Data curation; Writing – original draft; Writing – review & editing;
Visualization; Supervision; Project administration; Funding acquisition. For example:

    ## Contributions
    Surname1: Conceptualization (lead), Methodology (equal), Supervision, Funding acquisition.
    Surname2: Software, Formal analysis, Methodology (equal), Writing – original draft.
    AI tools: <assistant> — drafted test scaffolding and refactors; directed and reviewed by Surname2.
    Funding: <as the agreement allows>.

**Read when** a paper, poster, report or release names its authors or contributors: [`details/part-01-credit.md`](details/part-01-credit.md).

> RULE: **The PI is always first or last author, and always the corresponding author.**

> RULE: **A student is an author when they did a substantial part of the work, reviewed the manuscript, and agree to be named; otherwise they are acknowledged.**

> RULE: **The defaults are a starting point: record the project type and any departure in `DECISIONS.md`.**

### Naming

**Read when** a repository, folder or file series is named, or a person is named in prose or a
citation: [`details/part-01-naming.md`](details/part-01-naming.md).

Headings there that other text cites:

- [*Repository names lead with what the searcher already knows*](details/part-01-naming.md#repository-names-lead-with-what-the-searcher-already-knows)

> RULE: **Pay it with metadata, never with a rename**

> RULE: **In prose, surname alone — no suffix, no honorific, no first name.**

> RULE: **Never invent the abbreviation — look it up.**

> RULE: **Count both substitutions before renaming, and count them again immediately before running
> the replace.**

---

## Part 2 — Archetypes

**Read when** a repository is created or gains an archetype:
[`details/part-02-archetypes.md`](details/part-02-archetypes.md).

Headings there that other text cites:

- [*Split when someone consumes one half without the other*](details/part-02-archetypes.md#split-when-someone-consumes-one-half-without-the-other)

> RULE: **Start in F where anything is being measured; start in A everywhere else.**

> RULE: **Each raw file has a sidecar, written at capture, that is its run-log entry:**

> RULE: **Split when someone consumes one half without the other. Otherwise keep one repository and
> enforce the boundary with a test that fails.**

**Read when** a published number came from code being replaced:
[`details/part-02-archetype-p.md`](details/part-02-archetype-p.md).

> RULE: **Everything that produced the published result is preserved verbatim. Exactly one
> implementation is maintained, and it is Python.**

> RULE: **Port the model *and* the reporting — but the test is the stage, not the file.**

> RULE: **State the test, not a convenient stronger version of it**

> RULE: **Figures read cleaned output, never raw.**

> RULE: **Keep the two claims apart — the claims, not necessarily the files.**

> RULE: **Where the original can still be run, reconcile against it. Where it cannot, reconcile
> against the published numbers**

> RULE: **Grep the source for variable BOUNDS before believing a port is complete.**

> RULE: **The archived original is frozen only once the work is finished.**

---

## Part 2b — Folders that are not repos

**Read when** the folder is not a repository, syncs, or holds a repository with no remote:
[`details/part-02b-folders-and-sync.md`](details/part-02b-folders-and-sync.md).

Headings there that other text cites:

- [*Git and syncing folders: four axes, decided separately*](details/part-02b-folders-and-sync.md#git-and-syncing-folders-four-axes-decided-separately)
- [*When the answer is: no git at all*](details/part-02b-folders-and-sync.md#when-the-answer-is-no-git-at-all)
- [*The pointer treatment*](details/part-02b-folders-and-sync.md#the-pointer-treatment)

> RULE: Most project folders should never be repos.

> RULE: **code lives in `code/`, with the year in the subfolder name**

> RULE: **Sensitivity does not decide whether something has git. Activity does.**

> RULE: **Use the sync service's own file versioning, and encode the update rule in the filename:**

> RULE: **A dated file may be revised in place for three days after the date in its name.**

> RULE: **Precondition: exactly one machine edits this worktree.**

> RULE: **`--separate-git-dir` cannot cross a volume boundary.**

> RULE: **`bundle verify` needs a repository, and it is not the bundle.**

---

## Part 2c — The life of a project: starting one, and ending one

**Read when** a project, remote or record is created, renamed, moved, published or retired:
[`details/part-02c-project-life.md`](details/part-02c-project-life.md).

Headings there that other text cites:

- [*Git: when, and when not*](details/part-02c-project-life.md#git-when-and-when-not)

> RULE: **If Claude keeps a working log in a repository, name it `CLAUDE_LOG.md`. A student's
> journal is never a file in a repository.**

> RULE: **Use git when the thing changes and you would want to know what changed**

> RULE: **Publish to GitHub when at least one is true:** somebody else needs it; it must survive the
> machine; or it will be cited.

> RULE: **A record is deletable and a curated artifact is not.**

These two stay here in full, because every session meets them:

**A session's scratchpad is not storage.** It has the ergonomics of a working directory and the
lifetime of a cache, and nothing in the session announces the difference. One session lost every
build script behind a 42-slide deck when its scratchpad was stripped to an empty skeleton.
Another left two finished deliverables there, with a published rendering as their only other
copy. **A rendered or published output is not a copy of its source**: see *Corollary: generated
artifacts*. **Name the destination in the project before generating anything durable**, and
anything a deliverable depends on is durable. If work did start in the scratchpad, copying it out
is part of declaring the work finished.

**A project's design decisions are recorded in the repository, in `DECISIONS.md` at its root.**
One line per decision: `YYYY-MM-DD — <decision> — <why, one clause> — <who decided>`. A design
decision is one a later reader might reverse without knowing it was made: a model formulation, a
data source, a scope cut, a threshold. The why is the part no other record keeps: the code shows
what was done, and the paper what was found.

- When a person makes a design decision in a chat, the chat adds the line before it ends. A
  transcript lives on one machine and is not a record.
- Lines are never rewritten. A reversal or correction is a new line citing the date of the line
  it changes.
- Credit decisions (Part 1) and holdbacks (Part 0) get lines too. A holdback line says what and why,
  never how. Start from `templates/DECISIONS.md`.
- One log per project. Where a project has a repository, this is its log, and its `00-ADMIN/`
  README points here instead of keeping a second. A folder with no repository keeps its log in
  `00-ADMIN/` (Part 2b).
- Write it as if the repository were public, because it may become so. Record decisions about
  the work, never observations about a student (Part 0), and nothing an agreement keeps private.
  Name people by surname and students by role (Part 1), and never give an ID number.
- `CLAUDE_LOG.md` records what a chat did; `DECISIONS.md` records what a person decided. A
  decision gets its line here even when the log mentions it.

---

## Part 3 — Archetype T: code meant for instruction

**Read when** the change touches a notebook or text that students read:
[`details/part-03-teaching.md`](details/part-03-teaching.md).

> RULE: **The top of a teaching notebook is step-by-step. The bottom may be streamlined.**

> RULE: **One idea per cell.**

> RULE: **Never put the abstraction before the thing it abstracts.**

> RULE: **A teaching notebook sets up a discussion. It does not hold one.**

> RULE: **Write the alternative text in the same cell as the plot, at the moment you write the
> plot.**

---

## Part 4 — THE BOUNDARY

### Where the two halves contradict each other

| Question | Parts 1–2 say | Part 3 says |
|---|---|---|
| Configuration | Outside code, never hardcoded (rule 2) | No config dict at the top — every cell becomes a lookup rather than a decision |
| Abstraction | One source of truth; never duplicate a function | No function definitions in the teaching section. None. |

Both are right. They are describing different artifacts.

### The resolution

> **`src/` is governed by Parts 1–2. `notebooks/` is governed by Part 3.
> Neither half gets to win on the other's territory.**

Concretely:

- Hardcoded **knobs** in a teaching notebook are **correct**, not debt. Do not
  refactor them into a config dict. See *Tables versus knobs* below for the one
  class of number that does belong in a file.
- A step written out by hand in a notebook that also exists in `src/` is
  **correct**, not duplication. Do not DRY it away.
- Conversely: a helper used by one caller in `src/` is fine; a helper function in
  the *teaching section* of a notebook is not.

### Tables, the two-folder shape, and the agreement assertion

**Read when** the repository has both `src/` and `notebooks/`:
[`details/part-04-boundary.md`](details/part-04-boundary.md).

Headings there that other text cites:

- [*Tables versus knobs — the one class of number that leaves the notebook*](details/part-04-boundary.md#tables-versus-knobs--the-one-class-of-number-that-leaves-the-notebook)
- [*And the table has to be reachable from wherever the notebook runs*](details/part-04-boundary.md#and-the-table-has-to-be-reachable-from-wherever-the-notebook-runs)
- [*Corollary: generated artifacts*](details/part-04-boundary.md#corollary-generated-artifacts)

> RULE: **A number the notebook hands to the package may stay hardcoded — the assertion proves both
> sides used it. A number both sides look up independently must live in one file both sides read —
> nothing else can prove they agree.**

> RULE: **The URL names a ref, and for anything handed to students that ref is a release tag.**

> RULE: **Every teaching notebook ends with a cell that imports the package, runs the same case, and
> asserts the two agree:**

> RULE: **A tolerance must sit between the noise and the effect**

> RULE: If a notebook, document or dataset is **generated by a script**, the script is the source of
> truth and the artifact is a build output.

---

## Part 5 — Shipping teaching material

**Read when** a release, tag, licence, citation or DOI is made:
[`details/part-05-shipping.md`](details/part-05-shipping.md).

Headings there that other text cites:

- [*The DOI does not need remembering*](details/part-05-shipping.md#the-doi-does-not-need-remembering)

> RULE: **One click, no install.**

> RULE: **Runs top to bottom on a clean machine with no local files.**

> RULE: **Choosing nothing is choosing.**

> RULE: **In the paper, the VERSION DOI. In `CITATION.cff`, the concept DOI.**

> RULE: **Make the tag yourself, on the exact commit, before releasing.**

---

## Part 6 — Verification: the bugs that produce plausible output

**Read when** the work reports a result as correct, changes a check, or ships a path others run:
[`details/part-06-verification.md`](details/part-06-verification.md).

Headings there that other text cites:

- [*Every number in the prose comes from a run*](details/part-06-verification.md#every-number-in-the-prose-comes-from-a-run)
- [*Test the probe before you trust a clean result*](details/part-06-verification.md#test-the-probe-before-you-trust-a-clean-result)

> RULE: Reading does not find these. Only running does.

> RULE: Domain invariants belong in assertions, not in prose.

> RULE: **A check that only ever runs where the code already lives will pass forever while the
> published path is broken.**

> RULE: **Block the dependency and import for real.**

> RULE: **Prove it fires: inject the original defect, watch the check fail, restore, watch it
> pass.**

> RULE: **A search that is supposed to return zero must first be shown capable of returning
> non-zero.**

> RULE: **Against what: the authority, not a neighbour.**

> RULE: **By how much: print the margin.**

> RULE: **Over what: a check's name is a claim about its reach.**

> RULE: **The moment to check a pre-push requirement is the moment nobody is looking.**

> RULE: **If it deploys to GitHub there is no choice — it is `main`.**

> RULE: **Never rename by creating `main` and leaving `master` behind.**

> RULE: **`gh api repos/<owner>/<repo>/branches/<name>` is not an existence check.**

> RULE: **Fix the pattern, not the line: every copy, in every repository the code reached.**

> RULE: **A check that passes only with a workaround has failed.**

---

## Part 7 — Auditing an existing set of notebooks

**Read when** the change touches a notebook or text that students read:
[`details/part-03-teaching.md`](details/part-03-teaching.md).

> RULE: Measure, don't estimate.

---

## Part 8 — Anti-patterns

*Retired.* Each anti-pattern now sits with the rule it breaks: version control by filename in
Part 2c, *Git: when, and when not*; duplication in Part 0, *Why a pointer and not
a drop-in copy*.

---

## Part 9 — Working style

- Explain trade-offs rather than presenting one option as the only choice. The
  *why* matters more than the scaffolding.
- Say when a convention doesn't fit the work. These are defaults, not laws; say so
  rather than quietly ignoring one.
- **Verify by running.** Don't say code works: execute it, run the tests, show the
  output (Part 6).
- Prefer the boring, standard tool over the clever one. Research and teaching code
  both outlive their author's memory of them.
- Measure before planning a fix. An audit that reports counts is actionable; one
  that reports impressions is an opinion.

---

## Part 10 — Things to copy

Everything to copy is in [`templates/`](templates/README.md). The **files** are a smoke test, a CI
workflow, the clean check, `CITATION.cff` and `DECISIONS.md`, each with its guidance in comments.
That directory's README also lists the bring-up steps that are not files, the ones most often
skipped.

### The pre-ship checklist

Moved to [`templates/pre-ship-checklist.md`](templates/pre-ship-checklist.md).

### The prompt block

Moved to [`templates/teaching-code-prompt.md`](templates/teaching-code-prompt.md).

---

## Part 12 — Working alongside other sessions

*(Part 11 is reserved for a project's own file — see Part 0.)*

Several sessions run at once on this machine, in different folders, sometimes on one repo. These
rules are about shared mutable state and about how you know a thing you claim to know.

### The one-writer rule, stated properly

> **At most one chat may WRITE to a given folder at a time.**
> Any number may read.

The rule is about **shared mutable state**, not about chats. Two chats are only dangerous when
they can touch the same thing. Which case you are in decides everything:

| Situation | Safe? | Why |
|---|---|---|
| **Different folders** | **Yes — no coordination needed** | Separate files, separate repos, separate memory. Run as many as you like. |
| **Same folder, no git, different files** | **Mostly** | Each edits its own files. Two remaining risks: a folder-wide operation (a rename, a cleanup script), and both editing a shared `TODO`/`CONTEXT` file. |
| **Same folder, same git repo** | **No — this is the one that bites** | Even editing *different* files, they share git state: one index, one HEAD, one branch. |

That third row is the non-obvious one. Git state is shared even when files are not:

- One chat's commit sweeps in whatever the other chat has staged (verified in a scratch repo)
- A `git checkout` or `git reset` in one chat changes files under the other chat's feet, silently
- `.git/index.lock` contention makes one of them block or error

#### So: can one chat do PowerPoints while another does reports?

**Yes — put them in different folders and it is completely fine.** Decks in the presentations
folder, reports in the project folder. That is the good case and needs no ceremony.

**Same folder is the question to ask.** If both are in one folder and it is a git repo, see *The
branch rule — it is actually a WORKTREE rule*, below. If it is not a repo and they genuinely touch
different files, it usually works — just keep both of them out of any shared index file, and do not
let either run something folder-wide.

---

### Committing when you are not the only writer

```bash
git commit -m "message" -- path/one.md path/two.md
```

**Not** `git add <paths>` followed by a plain `git commit`. A plain `git commit` takes the
**entire index**, including files another session staged. Verified in a scratch repo 2026-09-02.

**A new file needs one more step, and it is where both recorded sweeps happened.** `git commit
-- <path>` refuses a file git has never seen, and the natural recovery, `git add` and then a
plain commit, is the pattern above. Stage your own new files by exact name, then commit with
the same paths:

    git add -- notes/new-note.md
    git commit -m "message" -- notes/new-note.md README.md

**Never stage by directory in a shared repo.** `git add -A notes` takes every untracked file under
`notes/`, including another session's half-written one, because a path scope cannot express
authorship. The result is a commit whose message is false about part of its content, and nothing
reports it until someone asks the history who wrote a file. A push is wider still, since it sends
every local commit, including one another session left unpushed on purpose. Read
`git log origin/<branch>..HEAD` before pushing from a shared clone.

Otherwise:
- **Commit is the handoff.** Before leaving a chat, have it commit its own work.
- **Orient before writing.** New chat in a repo starts with `git log --oneline -5` and `git status`.
- Never leave a dirty tree for the next agent.

---

### Verify the outcome, not the step

**A step reporting success is not evidence that it worked.** This came up four separate times on
2026-09-03, in four different tools, and it is the single most repeated lesson of that day:

| The step said | What was actually true |
|---|---|
| Script parsed cleanly | It had never been run |
| Script ran and reported "stored" | The masked prompt swallowed the paste; 1 character stored |
| Checker flagged a value red | The value was a valid numeric id; the *check* was wrong |
| `git push` succeeded | Netlify built a different branch; the site never changed |

Each was caught by looking at the **result** rather than the exit code — the token's length, the
site's HTML, the file's bytes.

**So: name the observable that proves the goal, and check that.**

| Doing | Do not verify | Verify |
|---|---|---|
| Setting a credential | "the command ran" | its length and that a call using it succeeds |
| Deploying a site | "the push succeeded" | fetch the live URL and grep for something only the new build contains |
| Writing a script | "it parsed" | run it |
| Porting code | "it runs" | its output matches the original's |
| A DNS change | "the site loads" | A **and** MX both still resolve |
| Writing through an API | "it returned 2xx" | read the object back and find something only your write contains |

**It runs in both directions.** One *failure* is not evidence either. An OSF token was reported
broken on a single 401 and told to be regenerated; a retry returned 200. Against a flaky remote
service, one call is not a measurement - retry before concluding a credential is dead, especially
when the remedy is to destroy and replace a working one.

**For a write, a reported failure is not the state either, and a retry is not neutral.** A
create reported as rejected had already been applied, so retrying it would have made a
duplicate. Before retrying any write that is not idempotent, read back whether it landed, and
guard every create with a "does this already exist" check. The positive direction fails in the
same way: an accepted-for-processing `202` has been observed producing no object at all, and a
publish call printed success while cascading to children it never mentioned.

**Compare what you read back by content, not by bytes.** Services rewrite what they store:
they expand links and reorder attributes, so comparing sent bytes with stored bytes fails a good
write. Search the parsed value for a phrase only your write contains. This is *state your
normalisation* when the server normalises for you.

The failure this prevents is the worst-shaped one: **nothing errors.** A push that succeeds against
the wrong branch reports success at every layer, so the search starts by looking for a build failure
that never happened.

### Worktrees, evidence, subagents and unattended runs

**Read when** another session, subagent, worktree or unattended process shares the work, or a
search, scrub or rotation result is reported:
[`details/part-12-sessions.md`](details/part-12-sessions.md).

Headings there that other text cites:

- [*The branch rule — it is actually a WORKTREE rule*](details/part-12-sessions.md#the-branch-rule--it-is-actually-a-worktree-rule)
- [*"No trace" requires enumerating replicas, not deleting the visible copy*](details/part-12-sessions.md#no-trace-requires-enumerating-replicas-not-deleting-the-visible-copy)

> RULE: **Rule:** parallel writers on one project → worktrees, never branches-in-one-folder.

> RULE: **Absence of revision is weak evidence. Evidence of use is strong.**

> RULE: **State your normalisation before quoting a hash.**

> RULE: **Check whether you can answer before saying you cannot.**

> RULE: **Redact for display. To decide, ask a question whose ANSWER is safe to print**

> RULE: **Check the selection with a different kind of evidence than made it.**

> RULE: **Record them as separate items with separate evidence, never in one sentence.**

> RULE: **Spawn when the search is wide and the answer is narrow, and nothing gets written.**

> RULE: So an unattended run gets **read access and produces findings**. A supervised session acts
> on them.

> RULE: **Peers and subagents are not substitutes.**

> RULE: **Warn on unreachable, block only on a confirmed "behind."**
