# Part 6 module: verification

*A module of the standard. [`CLAUDE.md`](../CLAUDE.md) holds every rule that applies to every
session, states this module's condition, and quotes its boxed rules. This file holds the rules for
that condition, with their reasons.*

**Read when** the work reports a result as correct, changes a check, or ships a path others run.

---

## Part 6 — Verification: the bugs that produce plausible output

Reading does not find these. Only running does. Every one of the following shipped
and looked fine:

- **A silently empty object.** An API called in the wrong order returns an empty
  model / frame / result. It "succeeds," reports success, evaluates to zero, and
  passes any assertion written against it. Guard with a *shape* assert —
  `assert len(result.rows) > 0`, `assert model.n_constraints > 0` — not a
  status check.
- **Default-argument capture.** `def f(..., n=GLOBAL)` freezes the value at
  definition time. Sweeping `GLOBAL` afterwards changes nothing, silently, and the
  reader concludes the sweep did nothing interesting.
- **Stale embedded source.** Code pasted from a module into a notebook (or into a
  slide, or a doc) is a snapshot. It does not update. See Part 4.
- **Chained assignment / aliasing.** `a = b = c` binds a name to the wrong object.
  Caught by execution, never by review.
- **Cell-order dependence.** A cell that only works because of what an earlier
  *manual* run left in the kernel. A fresh-kernel top-to-bottom execution is the
  only real test; a static scope check catches most of it cheaply.
- **Comparing two different measurements.** A value taken from an early-terminated
  run, differenced against one computed exactly, produced an impossible negative
  statistic. If two numbers are compared, one function should produce both.
- **Comparing two things that were not asked the same question.** A "cost of X"
  came out negative because one configuration was required to satisfy a constraint
  the other was free to ignore. Match the comparison before interpreting the
  difference.

### Assert the theory in code

Domain invariants belong in assertions, not in prose. When they fail, the plumbing
is wrong — not the science. Examples of the shape: a chain of bounds that must stay
ordered, an approximation that must not beat the exact answer it approximates, a
quantity that must be conserved, a value that cannot go negative, a wrapper
reproducing a hand-built result.

### Non-reproducible prose

If prose names a specific outcome — *"it charges in hours 11–16"*, *"the second
iteration is where it drops"* — **verify the answer is unique.** Wherever several
answers tie, different libraries, versions, orderings or seeds hand students
different results and your text is wrong for some of them.

Two fixes, in order of preference: add a small real effect that breaks the tie (a
decay, a cost, a tolerance) — then say so, because ties are a real thing and
detecting one is worth teaching; or, where the degeneracy is *structural* and no
perturbation fixes it, assert only the invariant quantities and **teach the
degeneracy** instead of asserting the path.

### Every number in the prose comes from a run

Not from memory, not from an earlier draft. This decays silently and continuously:
a parameter changes, every downstream figure in the narration is now wrong, and
nothing complains. Automate it — a checker that extracts numbers from markdown and
compares them against the executed outputs — because a human will not re-check
forty figures after every edit.

---

### The published path is not the path you develop on

> **A check that only ever runs where the code already lives will pass forever while the published
> path is broken.**

Measured 2026-09-05: three published repositories carried an *Open In Colab* badge pointing at a
notebook that **could never have run.** Every cell had been compiled and every suite passed.
Neither check touches what a stranger does.

Compiling proves a cell parses. A suite imports the package from a **source checkout**, where the
data already sits in the right place. The published route — install into a fresh interpreter, then
read data — had never once been executed.

Five defects, every one invisible to a passing suite:

| Defect | Why the suite missed it |
|---|---|
| `pip install git+https://…` ships the package, not `data/` | see Part 4, *And the table has to be reachable from wherever the notebook runs* |
| `Path(__file__).resolve().parents[2]` | correct only in a source checkout; from site-packages it lands on `Lib/`, so the error reads like a corrupt download |
| a relative `"../scripts/run_all.py"` | resolves outside the repo the moment the notebook runs from anywhere but its own folder |
| `subprocess.run(capture_output=True)` printing only `.stdout` | swallows stderr; a failing script printed one empty line and looked like it had done nothing |
| an undeclared dependency | `from IPython.display import Image`, unused, surviving a notebook extraction — invisible on Colab, which ships IPython, and fatal anywhere else |

**Before a badge ships, clone the repository from GitHub into a clean environment and execute every
cell.** It is the only check that walks the path a reader walks. On a private repository the reader
walks it only after granting Colab access to the organisation, a step that applies even to a
notebook with no package and no data: see Part 4, *And the table has to be reachable from wherever
the notebook runs*.

Three rules follow from that list:

- **Never `capture_output=True` while printing only `.stdout`.** Print both streams and the return
  code, or do not capture. That one hid another defect for a full day.
- **Derive paths from the installed package, never from the working directory** or from `__file__`
  walking upward. The two differ only off the development machine, which is where nobody looks.
- **Guard the dependency list with a test that parses imports** and fails on anything not declared
  in `pyproject.toml` or the standard library. **Scan, do not import** — importing may execute the
  model. And **read `pyproject.toml` rather than restating its list inside the test**: a restated
  list is a second copy that nothing compares, so the guard against drift drifts first.

The operating system is part of the published path. A script that spawned `python3` never failed
in CI, which ran it only on Linux, where `python3` exists. On the lab's Windows machines, which it
was written for, it failed at the first line (found 2026-12-12). See *A fix covers every copy*,
below.

---

#### A claim about what something NEEDS cannot be checked by reading it

**Dependencies are transitive, and the text carries no evidence of them.** A notebook that
claims to need no solver says `import <your package>`; whether that reaches a solver depends
on files the notebook never names.

Measured in two repositories on the same day. In one, `import fews_stochopt` pulled in
`gurobipy`, `numpy`, `pandas`, `scipy` and `yaml`, because the package's `__init__` imported
a model module that imported the solver - so **the licence-free notebook failed at import on
exactly the machine it exists to serve.** The guard watching it searched the notebook source
for the string `gurobipy`, which a transitive import does not contain, and passed.

> **Block the dependency and import for real.** A `MetaPathFinder` that refuses the name,
> then import the package, every module the claim's path touches, and every third-party name
> parsed out of the committed notebook.

Two ways to make the claim true, both in use: resolve names lazily so the public API is
importable without the heavy dependency (PEP 562 `__getattr__`), or put the importable
surface in its own module that neither builds nor solves. **Having neither is the failure.**

**Test the blocker before believing it.** One implementation used `find_module`, removed from
modern Python, so it blocked nothing and the run that passed had proved nothing at all.

**Injecting the wrong defect proves nothing either.** Making a package import its model
module eagerly does *not* fail this check if that module already imports the solver lazily -
correctly, because there is no defect. The defect is a **module-level** import reached by an
**eager** one. Against that, 8 of 10 such tests go red while a source grep still returns
false.

**The same holds for a fix: the probe that proves it is one that failed before it.** A
whitespace-split fix was "verified" with injected files whose names had no space, and that probe
passed before the fix too. Run the probe against the unfixed code and watch it fail. An
injection can also change nothing because the code it breaks never runs, so show that the site
executes before you read a green result as coverage.

#### A check must be shown to fail

**A guard that has only ever passed is indistinguishable from one that cannot fail.**

The dependency guard above was written *because* an undeclared import shipped — and it passed from
the day it was written while hardcoding the very list it checked against, so it would have missed
exactly the change it existed to catch. Nothing about a green run said so.

**Prove it fires: inject the original defect, watch the check fail, restore, watch it pass.**

    AssertionError: imported but not declared in pyproject.toml: ipython (model.py).
      Either add it to [project] dependencies or remove the import.

That is a measurement. A green suite on its own is not.

This is *test the probe before you trust a clean result* (below) in a second setting — there a
search that should return zero, here a test that should pass. **Both are instruments whose negative
result means nothing until they have produced a positive one.**

Two traps specific to guards of this kind, both found while fixing the one above:

- **A conditional import silently deletes the guard.** `tomllib` is standard library from 3.11 and
  these repos declare `>=3.10`. `pytest.importorskip` is the reflex and is **wrong**: on 3.10 it
  skips the test and reports green — this rule's own failure mode wearing a different hat. Declare
  the backport, `tomli; python_version < '3.11'`, so the check always runs.
- **A distribution name is not always the module it installs.** `scikit-learn` installs `sklearn`.
  A name comparison will quietly pass an undeclared import the day someone adds a package where the
  two differ. Record it as a known limit and add an explicit map — **do not loosen the check to
  accommodate it.**

#### Test the probe before you trust a clean result

Scanning a repo's whole history for credential-shaped values returned **zero matches.** A session
nearly recorded “nothing exposed”. The probe was broken — a wrong `git grep` invocation against a
commit tree, so it searched nothing. **Searching nothing and finding nothing looks exactly like
searching everything and finding nothing.**

What caught it was running the same probe against a commit already known to contain the string. It
returned four files at once.

> **A search that is supposed to return zero must first be shown capable of returning non-zero.**
> Point it at a known positive — an old commit, a copy, a line you add on purpose — and confirm it
> fires. Only then does a clean result mean anything.

This is the sharpest form of the pattern already in this section: **a narrow check that agrees with
itself.** It is worst for absence checks — secret scans, “did the substitution leave survivors”,
“is the old name gone” — because there the *desired* answer and the *broken* answer are the same
output, so nothing about the result invites a second look.

**A working probe can still ask the wrong question.** The canary proves the tool fires. It does
not prove the thing is *named, stored and served* where you looked, and each of the following
zeros was a correct answer to the query and a false answer to the question: a deck searched by
filename whose content sat in three other decks under other names; a folder spelled `Syllubus`;
scraped text holding non-breaking spaces, so a multi-word match reported an updated page as
unchanged; an API endpoint that lists one kind of quiz and not the newer kind; a topic present
only as a column in a data file, at another scale. **Point the canary at a positive of the same
kind as the target**: a known instance under a different name, encoding or endpoint. Where none
exists, search on a second, independent key (content for a filename, a title for a path, a
number for a word), and normalise before matching. **Report the query with the result.** "Not
found under `X` in `Y`" is a measurement; "missing" is a conclusion the search never reached.
*"No trace" requires enumerating replicas* (Part 12) is the same failure with locations in place
of names.

#### A passing check shows what it compared, by how much, and over what

Watching a check fail proves it *can* fire. It does not show that the run in front of you
compared the right thing, with room to spare, across everything its name claims. A check that
prints only "passed" hides all three, and each has hidden a real defect:

- **Against what: the authority, not a neighbour.** Assertions written against *displayed* numbers
  test the rounding. A byte comparison against output the same machine just wrote passes only there
  (see Part 4, *Corollary: generated artifacts*). Two worked examples compared with each other
  looked inconsistent, when both were consistent and both contradicted their document's rule.
  **Copies meant to be identical are compared with each other**, as Part 4 does. **Instances meant
  to follow a rule are each compared with the rule.**
- **By how much: print the margin.** Print the compared values and their difference, as the
  agreement assertion does. A check that went vacuous whenever an error was exactly zero, and a
  bit-exact comparison that failed only on CI, were each caught by a printed number.
- **Over what: a check's name is a claim about its reach.** A test named "no absolute paths in
  source" opened one file, and the leak it existed for shipped in a notebook it never read. A style
  guard covers what is drawn through it, not a chart another library rasterised, and a geometry
  check cannot see inside an image. Print the count of inputs actually read, and say what the check
  does not cover.

#### A fix covers every copy

On 2026-12-13 a cross-validation script that spawned `python3`, which a stock Windows install does
not have, was fixed in one repository. The same call sat in a test fixture of that repository, and
in eight places in a second repository that had copied the code. A person asking found them a day
later. No check did: the fix had addressed the line in the stack trace, not the pattern that put
it there.

> **Fix the pattern, not the line, in every copy you can find.**

Search for the cause, not the symptom: here every hardcoded `"python3"`, not the one call that
failed. Fix the copies in the same change, or open an issue in each repository the change does not
reach and name it in the pull request. Two repositories carrying the same code is the drift Part 0,
*Why a pointer and not a drop-in copy*, describes, one level down.

#### A check that passes only with a workaround has failed

The same defect lived a day longer because the clean check that first hit it, on 2026-12-12, was
made to pass: a `python3` alias went into the local test environment and the result was recorded
as PASS. The alias existed on one machine, so the defect it covered was still there for everyone
else. Two days later the same session did it again in another repository, that time saying so in
the pull request, which is how the pattern was named.

> **A check that passes only with a workaround has failed.** Record it as failing, say what the
> workaround was, and fix the cause before the change merges.

A workaround is anything the fresh clone does not carry: an alias, a local install, an edited
environment.

---

### A requirement that lives only in prose has already failed

Written down, a requirement gets read **after** the thing it was meant to prevent. Made to fail, it
gets read **before**.

Six were recorded as prose across 2026-09-02 to 09-04. Every one was cheap to check. Not one
announced itself:

| Recorded as prose | What it actually was |
|---|---|
| “the portable half is byte-identical to the source” | named no version; wrong for a day |
| “`credscan` clean over 111 files” | nothing proved the scanner could fire |
| “substitute `USERNAME`” | the hardcoded repo name beside it was the larger half |
| “see `CLAUDE.md` Part 4” | that file no longer contained a Part 4 |
| “the credential was rotated” | it was scrubbed, not rotated; the key stayed live |
| “the badges point at this repo” | 45 named a branch that did not exist |

> **The moment to check a pre-push requirement is the moment nobody is looking.** A person reads
> prose when they are already looking, which is after the push.

Turn it into something that fails: a test, an assertion, a CI step. **Commit it red** if the
condition is not yet met — a suite that stayed green over 45 badges pointing at a nonexistent branch
was reporting the wrong thing, and making it fail is what turned the requirement from a claim into a
measurement.

**Guard it against passing vacuously.** A check that finds nothing to check must say so rather than
report success over an empty set — `assert found, "no badge URLs found at all"`. For a search
that should return zero, see *Test the probe before you trust a clean result*, above.

#### The address is longer than it looks

The branch is part of the address: see Part 0, *How this document reaches a project: it is
pointed at, never copied*.

**Set the branch once, machine-wide, so it is never a per-repo question:** see
[`NEW-MACHINE.md`](../NEW-MACHINE.md), step 2.

**Which is which, so the question is never reasoned out under pressure:** `master` is **git's**
default and `main` is **GitHub's**. A bare `git init` still produces `master` in git 2.51 unless
`init.defaultBranch` is set; GitHub has created `main` since October 2020, and every badge, raw
URL, Pages build and CI default followed it. **If it deploys to GitHub there is no choice — it is
`main`.**

**The rename is free before the first push and never again.** With no remote, `git branch -m master
main` leaves nothing behind, and badges already naming `main` simply start resolving. After a push
it means renaming a live default branch, which leaves a stale branch that still resolves and serves
quietly older content.

#### When the free window has already passed

Naming the expensive case and stopping there is what this section used to do, and it left the
common situation unanswered. **Rename through the host's own rename**, which moves the branch,
retargets open pull requests and redirects the web UI. Then fix the two things it does not, both
of which are silent:

    existing clones      git branch -m master main
                         git fetch origin --prune
                         git branch -u origin/main main
    hardcoded URLs       every /blob/master/ and /raw/master/ already copied out

**Never rename by creating `main` and leaving `master` behind.** Two branches that both resolve
will drift, and the stale one goes on serving older content to anyone who reaches it — the defect
the rename was meant to remove, now with a second copy. Observed on one repository where the
abandoned branch sat **66 commits** behind while the site itself deployed correctly from `main`:
nothing was broken, nothing reported it, and only a clone or a direct link would have found it.

**A deployed site is not evidence the branches are right.** Check what the host builds from and
what branches exist, separately — the first can be correct while the second is not.

> **`gh api repos/<owner>/<repo>/branches/<name>` is not an existence check.** Asked for a branch
> that does not exist, it has been observed returning **a different branch** rather than failing,
> which reads as confirmation. Use `git ls-remote --heads`, which lists what is actually there.
> Same shape as every other probe in Part 12 that agreed with itself.
