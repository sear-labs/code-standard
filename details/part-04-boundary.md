# Part 4 module: the boundary, in detail

*A module of the standard. [`CLAUDE.md`](../CLAUDE.md) holds every rule that applies to every
session, states this module's condition, and quotes its boxed rules. This file holds the rules for
that condition, with their reasons.*

**Read when** the repository has both `src/` and `notebooks/`.

---

## Part 4 — THE BOUNDARY

### Tables versus knobs — the one class of number that leaves the notebook

The rule above is right about parameters and wrong about instance data, and the
distinction is not stylistic. It falls out of the agreement assertion itself:

> **A number the notebook hands to the package may stay hardcoded — the assertion
> proves both sides used it.
> A number both sides look up independently must live in one file both sides
> read — nothing else can prove they agree.**

Call the first a **knob** and the second a **table**.

- A **knob** is a scalar carrying a concept: a discount rate, a learning rate, a
  breakpoint count — anything the narration explains, or invites the reader to
  change. It stays written out in the cell. Seeing `NBP_REV = 7` beside the
  sentence explaining what a breakpoint mesh does *is* the lesson, and the
  notebook passes it into the package explicitly, so the assertion covers it.
- A **table** is instance data: many entries, indexed by the model's own sets,
  named nowhere in the prose. Typing it into the notebook and again into the
  package duplicates *data* with nothing comparing the copies — the same failure
  as duplicated code, one level down, and harder to spot, because a mismatch
  surfaces as a failed assertion pointing at the model rather than at the number.

So tables live in `data/raw/` and both sides read them. Three requirements make
the loaded version teach *more* than the literals it replaces, not less:

1. **Render the table.** A printed frame reads better than a page of dict
   literals.
2. **Show the key structure.** A frame shows rows and columns; the model indexes
   by `(stage, region)`, or whatever its sets are, and every constraint below
   looks values up by that key. Print the dictionary form so the index set is
   explicit rather than implied by punctuation.
3. **The package takes the data as an argument and never re-reads the file.**
   Then a reader who edits a value sees it flow into both the hand-built model
   and the check, and the assertion stays green. A check that punishes
   experimenting is a check that gets switched off.

#### And the table has to be reachable from wherever the notebook runs

`data/raw/` is a path, and a path is true of the development machine. Three of
this organisation's repositories reached that conclusion separately and answered
it three different ways, which is the signal that the standard was silent rather
than that the projects disagreed:

    clone the whole repo in the setup cell        works; needs git and a public repo
    vendor a second copy of every CSV into the    works; two copies of every table,
      package, with a drift test                    plus a guard to watch them
    read a raw file URL in the notebook           works; the URL is then written
                                                    out once per notebook

**The reason any of this is needed is that `pip install git+https://…` ships the
package and NOT `data/`.** A data directory at the repository root is not package
data and never enters the wheel — which is already recorded in Part 6 as a defect
that shipped in three published repositories.

**Resolve it in one function in the package, local copy first:**

    an explicit argument        a test, or a reader's own copy
    an environment variable     an override that needs no code change
    data/raw/ beside the code   a clone, or an editable install
    data/raw/ under the cwd     a notebook that has chdir'd into place
    the published raw URL       everything else

**The first two are NAMED, and a named location is honoured or refused — never silently
replaced by the next candidate.** Falling through hands a caller who pointed at their own
modified copy the numbers from the published branch, with nothing reporting it — the same
failure this section identifies for the URL-winning case, one position earlier in the list.
The later candidates are guesses and may fall through; an explicit argument and an
environment variable are instructions and may not.

**Local must win, and that is not a preference.** This section tells the reader to
edit a value in `data/raw/` and re-run, and the agreement assertion is supposed to
stay green because both halves picked up the edit. If the URL won, the edit would
do nothing at all — silently — and the notebook would go on reporting the numbers
on the published branch. Nothing fails; the reader is simply misled. **Test that
one case by name.**

Prefer the URL fallback to a vendored copy. It is one copy of each table, on the
published branch, and it needs no drift guard — the second copy is the thing that
goes stale, and a guard that watches it is a second thing to maintain.

> **The URL names a ref, and for anything handed to students that ref is a
> release tag.** `main` moves. A notebook fetching `main` silently changes its
> answer when somebody edits a table, which is *every number in the prose comes
> from a run* (Part 6) failing from the outside in. Part 1 rule 8 already says to tag what
> you hand out; this is where it bites.

**None of this gets round the repository being private.** Measured 2026-09-07: a
`raw.githubusercontent.com` URL on a private repository returns **404**, exactly
as `git clone` fails on one. The loading strategy is not what makes a notebook
reachable — publishing is. Decide that first and separately.

**For a reader without access, nothing does. For lab members while it stays private, Colab
needs a grant.** Measured 2026-12-17: a badge on a private repository in this organisation opened
only after the reader did two things. In Colab, *File → Open notebook → GitHub*, they ticked
*Include private repos*; then, on GitHub's authorisation page, they clicked **Grant** beside the
organisation. A member who is not an owner sees **Request** instead, and an owner approves it once
for everyone. If Colab was authorised earlier, that page does not come back: grant or request the
organisation at GitHub *Settings → Applications → Authorized OAuth Apps → Google Colab*. Without
the grant Colab reports a 404 on the correct path, which reads like a wrong path. Put these steps
in the README beside the badge.

The grant lets Colab fetch the notebook. It is not known to reach the code the notebook runs, so
treat that code as having no access: while the repository is private, a notebook that installs only
public packages and fetches no data from the repository needs the grant and nothing else.

Two shapes work while it is private, chosen by where the work is going rather than by whether it
is private today:

    self-contained notebook       no package, no data/; installs only public
                                    packages; needs the grant and nothing else
    package and data/, with an    the setup cell uses a token from Colab Secrets
      optional token                when one exists, the public route when none does

**A self-contained notebook suits an exploration that will not grow a package**, and is
restructured if it does. **Work heading for publication starts in the shape it will publish in**,
and the token bridges the private period: making the repository public removes the need for it
and changes nothing in the notebook. The setup cell, for a secret named `GITHUB_TOKEN` (not yet
run on Colab; the git and HTTP behaviour under it was measured locally):

```python
import os
token, why = None, "the secret is empty"
try:
    from google.colab import userdata
    token = userdata.get("GITHUB_TOKEN")
except Exception as e:  # not on Colab, no such secret, or this notebook not given access to it
    why = type(e).__name__
if token:
    os.environ["GITHUB_TOKEN"] = token     # the data resolver reads this
    os.environ["GIT_CONFIG_COUNT"] = "1"   # git, and pip through git, rewrite github.com URLs
    os.environ["GIT_CONFIG_KEY_0"] = f"url.https://x-access-token:{token}@github.com/.insteadOf"
    os.environ["GIT_CONFIG_VALUE_0"] = "https://github.com/"
print("GitHub token:", "found" if token else f"none ({why}); using the public route")
```

The token goes into environment variables, not a command line or a file. A failed `subprocess`
call prints its whole command, token included, into the cell's output. `!pip install
git+https://…` and `!git clone` inherit the variables and run through git, so both pick up the
rewrite. **The resolver reads `GITHUB_TOKEN` and sends it, as an `Authorization: Bearer` header,
only to `api.github.com`**: the contents endpoint at the tagged ref, with `Accept:
application/vnd.github.raw`, which GitHub documents for fine-grained tokens. It does not carry
the header across a redirect to another host. Measured 2026-12-17 against a private repository
in this organisation: with the rewrite a clone succeeded and printed no token, and a wrong token
failed without printing it either; the contents API returned 404 without the header and 200 with
it. A wrong token did not stop a public repository from cloning.

**After this cell, `git remote -v`, `git remote get-url` and `git config --list` print the token**
(measured for `git remote -v`). Do not run them, or print the environment, in a notebook whose
outputs are kept.

**The token is the reader's own: read-only, kept in Colab Secrets.** It never goes in the notebook,
its outputs or the repository. A fine-grained token with *Contents: read* fits. Its *Resource
owner* must be the organisation, not the reader, or the repository is not offered; the
organisation may have to approve fine-grained tokens before one works. The rewrite applies to every
github.com URL, so a second private dependency needs a token that covers it too.

### The shape: two folders, three roles

```
src/<pkg>/                  written for a machine to run a thousand times
data/raw/                   the instance tables both sides read
notebooks/
  00_walkthrough.ipynb      THIN: imports the package, holds no logic
  NN_topic.ipynb            TEACHING: builds by hand, asserts agreement
```

Same model, twice, **on purpose**. The notebook builds it by hand because that is
the lesson; the package builds it once because that is the code.

**The thin notebook is the cheapest reconciliation available.** It calls the same
functions the entry point calls and holds no logic of its own, so it cannot
drift — there is nothing in it to go stale. Worth having exactly once, as the
front door: it proves the install works and reproduces the headline numbers
before a reader invests an hour in the teaching notebooks.

### The agreement assertion — the mechanism that makes this safe

Deliberate duplication removes the usual protection, which is that only one copy
exists. Something must replace it. **Every teaching notebook ends with a cell that
imports the package, runs the same case, and asserts the two agree:**

```python
# TOL is set by what the computation supports - see 'The assertion is subject
# to the rule it enforces' below. 1e-9 for closed-form work; for a solver it
# cannot be tighter than the gap you solved to.
from mypkg.models import build_model
packaged = build_model(**PARAMS_USED_ABOVE).solve()
rel = abs(packaged.value - hand_built.value) / abs(hand_built.value)
assert rel < TOL, f"notebook and package disagree by {rel:.2e}"
print(f"notebook and package agree to {rel:.1e}")
```

**A teaching notebook without this cell is not finished.** This is not ceremony.
The failure it prevents is well documented and looks like this:

> One helper function pasted into eight notebooks. Over time three copies drifted.
> A bug was found and fixed — in three of the four places it appeared. The fourth
> was the notebook the published results came from. Nobody noticed for months,
> because nothing compared the copies.

Deliberate duplication is a design. Deliberate duplication with nothing checking
it is just duplication with a story attached.

#### The assertion is subject to the rule it enforces

An agreement assertion states a tolerance, and that tolerance is **two claims at once**. Only one of
them is usually noticed:

- **about the implementations** — that they compute the same model
- **about the computation** — that it is precise enough for the first claim to be testable at all

Get the second wrong and the check passes by coincidence. Measured 2026-09-04: two teaching
notebooks solved a MILP at `mipgap=1e-3` and `1e-6`, then asserted that notebook and package agreed
to `1e-9`. At a 1e-6 gap on an objective of 46,601 the solver may stop **0.047 short of optimal** —
so the assertion demanded agreement a thousand times finer than the solve was asked to deliver. It
held for months on one machine because both sides took the same path to the same vertex, and failed
the first time it ran on Linux.

**Solve at least as tightly as you assert.** If a check claims 1e-9, the computation behind it must
be good to better than 1e-9, or the check is testing **determinism rather than equivalence**.

**And a tolerance is a claim about the INSTANCE as much as the implementation.** That same `1e-9`
also asserted that no two integer solutions lay within a billionth of each other. That is a
statement about the data, and it was false: two solutions sat 3.6e-4 apart, and a coefficient
difference at the 1e-12 level — from deriving one curve two ways, which is the whole point of the
comparison — decided which was optimal. No seed, gap or ordering repairs that. Where the instance is
degenerate, assert the invariant that holds everywhere, record the looser tolerance as a deviation,
and say why.

This is the mirror image of a failure the same project hit four times during its migration: **a loose
MIP gap manufactures agreement** between things that differ. The two are one rule.

> **A tolerance must sit between the noise and the effect** — looser than what the computation
> cannot control, tighter than anything the check exists to catch. Placed at either edge it reports
> the edge.

### Corollary: generated artifacts

If a notebook, document or dataset is **generated by a script**, the script is the
source of truth and the artifact is a build output. Something must check that
regenerating reproduces what shipped. A build script and its output drift exactly
as fast as two pasted copies do, and for the same reason — nobody is comparing
them.

**The corollary reverses once anyone edits the output.** A generator is safe to re-run only while
its output is a pure build product. Once a person types into it (a workbook handed out to be
filled in, a deck touched up by hand, a register another team maintains), re-running destroys
that work, and it does so silently: the generator runs, reports success, and nothing records the
loss. **Say so where it is run**, not only in a README: have the script refuse to overwrite a
file modified since it last wrote it, or write beside it and say so. Once the output becomes
the source of truth, retire the generator, and leave a note beside the file saying it has
been retired.

**For a rendered image, "reproduces" has a limit, and the check must state it.** matplotlib
writes its own version into every PNG, and a tight bounding box is computed from font metrics, so
the same figure regenerated on another machine differs in bytes and even in pixel dimensions.
Compare images byte-for-byte only on the machine that maintains them. Everywhere else, compare
**presence**, and write beside the comparison that presence is all it checks. An exact comparison
run anywhere else passes only on the machine that wrote the files. Compare exactly what carries the
result, and test everything else for the property that matters — that a figure was regenerated,
not that its bytes match.

---

### Corollary: the agreement assertion protects the models, not the checks

This Part pairs `src/` with `notebooks/` and makes one assertion compare them. An archetype-A
project also has `scripts/run_all.py`, and that script should not hold a third copy of the model —
it calls the package. What it does hold is a second copy of the **checks**: the same invariants,
thresholds and tolerances the notebook asserts, written again in a different file.

**Nothing compares those.** The agreement assertion covers the model implementations and is silent
about the assertions themselves. So a threshold corrected in a notebook does not reach the script,
and the script's copy goes on being wrong with every test passing.

Measured on one repository, 2026-09-04 — every CI-visible failure was this shape:

    a licence guard fixed in the notebook and never in the script
    a plan comparison written four times - two notebooks, two script sections
    an SOS2 threshold written twice
    a component tolerance written three times

**A threshold, tolerance or invariant is a value with copies**, and the duplicate is where the fix
does not reach — sitting outside the very mechanism that protects the model beside it.

**The remedy is not to remember to grep.** That is a requirement living in prose, and Part 6 says
those have already failed. Remove the copies instead: a threshold used in two places **is a
parameter**, and Part 1 rule 2 already puts parameters in config. Put it in the package,
import it in both the notebook and `run_all.py`, and the duplication is gone rather than tracked.

Where it genuinely cannot be shared, **assert the copies against each other**. Two lines that fail
are worth more than an instruction to remember.
