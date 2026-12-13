# Part 5 module: shipping teaching material

*A module of the standard. [`CLAUDE.md`](../CLAUDE.md) holds every rule that applies to every
session, states this module's condition, and quotes its boxed rules. This file holds the rules for
that condition, with their reasons.*

**Read when** a release, tag, licence, citation or DOI is made.

---

## Part 5 — Shipping teaching material

Everything here is about the gap between "it runs for me" and "a student can run
it."

- **One click, no install.** Assume a student with a browser, a free account, and
  no software. In practice: a public repo, a hosted-notebook badge, and a first
  cell that installs pinned dependencies plus the package itself. A private repo
  forces token-pasting or vendoring the package into each notebook — which
  re-creates the duplication problem the split exists to remove.
- **Runs top to bottom on a clean machine with no local files.** Test this by
  deleting the files and running the whole thing. If a cell reads a file the
  student doesn't have, it must fail with an *explanation*, not a stack trace:
  fall back to generated data, print loudly that it has done so, and state that
  the fallback is not an acceptable submission.
- **Ship it executed.** Commit the outputs and figures. A reader without a licence,
  a GPU, or twenty minutes should still see what the prose refers to. This is
  rule 5's documented exception, and it is what makes every number in the prose
  checkable by the reader.
- **Respect the free tier explicitly.** Free/community licences and runtimes have
  limits, often undocumented and found only by probing. Anything past the limit
  ships behind a `SMALL = True` / `QUICK = True` switch that is **on by default**,
  printing what it changed and what a full licence would give.
- **Deliberate blanks fail with a message.** Where the student must choose,
  "run all" should not produce a bare `NameError`:

  ```python
  if "choice" not in globals():
      raise NameError("Choose one of the three options above. "
                      "This notebook will not choose for you.")
  ```

- **Tag what you hand out** (see Part 1, rule 8).

### Every published repo carries a licence AND a citation

A licence sets the terms of reuse. It does **not** get you cited — MIT requires only that the
copyright notice travel with the code, and no permissive licence compels a citation. These are two
mechanisms and a repo meant to be cited needs both.

**LICENSE** — MIT unless the repo has commercial potential, in which case weigh Apache-2.0 for its
patent grant. UTA encourages open-access models and leaves the choice to the author. Without a
licence the repo is under exclusive copyright, and the students you handed it to have no
permission to run it.

**A repo that ships data needs a second licence, because the first one does not cover it.**
This document requires instance tables in `data/raw/` and committed figures and results. MIT
and Apache-2.0 speak about *the Software*; they say nothing about a database right, so the
tables a reader was told to edit are the one part of the repo whose terms are unstated.

    code                          MIT, or Apache-2.0 where a patent grant is wanted
    data, tables, figures         CC0 where you want it used with no conditions;
                                  CC-BY where attribution matters and citation norms alone
                                  are not enough
    prose, slides, notebooks-as-text   CC-BY

Say which is which **in the LICENSE file or the README**, by path. A second licence with
nothing saying what it covers is worse than one, because now two documents claim the same
files.

> **Choosing nothing is choosing.** Zenodo's licence field is required and defaults to CC-BY,
> so an unstated choice becomes a stated one at deposit — see the DOI procedure below. And a
> repo with no licence at all is under exclusive copyright: a public host's terms let people
> view and fork, which is not permission to run, modify or teach from it.

**CITATION.cff** in the repo root. GitHub renders a "Cite this repository" button from it, which is
the whole point: people cite what is easy to cite, and friction is what stops them, not ethics.

**A "How to cite" section** at the top of the README, with the BibTeX ready to paste.

#### The DOI does not need remembering

Zenodo issues **two** DOIs on a connected repo:

- a **version DOI**, new for every release
- a **concept DOI**, which always resolves to the latest version and **never changes**

Put the **concept DOI** in `CITATION.cff`. It is correct for the life of the repo, so this is a
one-time edit and not a per-release chore. The order is forced — you cannot have a DOI before the
first release:

1. Add `CITATION.cff` with no `doi:` field
2. If the repo is private, ask Jones before making it public (see Part 0, *Contributions from
   outside the organisation are safe by construction*). Before making it public, restore the push and
   pull_request triggers that a private repository removes from `ci.yml` (Part 1 rule 6); CI then
   runs for the first time: **wait for it to pass on the commit you will tag before tagging**, because
   CI is the first check on a clean machine with only the declared packages, and a deposited
   version cannot be deleted, only superseded.
   Connect the repo in Zenodo, tag a release. **Set the licence on the deposit explicitly** —
   it is a required field and it defaults to CC-BY, so a repo licensed MIT is deposited under
   a content licence unless you say otherwise.
3. Zenodo mints both DOIs
4. Add the concept DOI to `CITATION.cff` and commit
5. Never touch it again

For a paper repo, cross-reference both ways: the paper's DOI in `CITATION.cff`, the code's DOI in
the paper's data-availability statement.

**In the paper, the VERSION DOI. In `CITATION.cff`, the concept DOI.** They are different
requests and the difference only appears later. `CITATION.cff` answers *how do I cite this
software* - which should follow corrections, so the concept DOI is right and never needs
touching. A data-availability statement answers *what produced these numbers* - which must not
follow corrections, because the paper's numbers came from one version and a corrected repo
produces others.

Since this repo stays unlocked precisely so errata can land, that drift is not hypothetical:
it is the intended behaviour of the policy. A paper naming the concept DOI resolves, forever,
to code that no longer matches it - and it resolves successfully, which is why nothing reports
it.

**Make the tag yourself, on the exact commit, before releasing.** `gh release create vX --target
<sha>` silently reuses an existing tag `vX` and ignores `--target`, and `gh release list` cannot
warn you, because a tag can exist with no release. Zenodo then mints a DOI for the wrong commit, and
a published version cannot be deleted, only superseded by the next one.

    git ls-remote --tags origin                 # confirm vX is unused
    git tag -a vX <sha> -m "..." && git push origin vX
    git ls-remote origin "refs/tags/vX^{}"      # must print <sha>
    gh release create vX --verify-tag

**A tag comparison must peel the ref.** `git ls-remote --tags` returns the **tag object** sha for
an annotated tag; `git rev-list -n1` returns the **commit**. Comparing those two manufactures a
mismatch on a tag that is perfectly in sync. Compare against `refs/tags/<name>^{}`, and say which
you used — the same rule as quoting a hash without its normalisation.

(sear-labs/geothermal-siting-sustainability-2025, 2026-10-01: a student's v1.0.0 tag at her import
commit, with no release, took the release. Zenodo published that commit without `.zenodo.json`,
under the repo's old name and without the author's suffix and ORCID. v1.0.1 from the right commit
superseded it.)
