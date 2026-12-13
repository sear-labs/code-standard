# Part 0 module: merge policy across the organization

*A module of the standard. [`CLAUDE.md`](../CLAUDE.md) holds every rule that applies to every
session, states this module's condition, and quotes its boxed rules. This file holds the rules for
that condition, with their reasons.*

**Read when** merge rights, visibility, collaborators or archive state change, or writing is about to be committed.

---

## Part 0 — What this document is, and why it is one document

### Merge policy across the organization

This document's own gate is the tightest in the org and **should not be copied everywhere by
reflex.** Gate on **how much depends on a repo**, not on what kind of thing it is.

Nobody is a bottleneck by virtue of having created a repo. GitHub permissions are role-based, and
the protection config is the only thing that decides who lands a change.

| | What a bad merge reaches | Who merges |
|---|---|---|
| This standard | every project, forever | Jones only |
| The teaching library | every course drawing on that topic, every year | Jones only |
| A published paper repo | one frozen release, plus errata | Jones **and the coauthors** |
| Active research | the work of everyone on that project | **the project team**, Jones included |

**Jones can merge anywhere** — he owns the organisation, and no table grants or removes that. The
column says who *else* can, which is the only part that is a decision. A research project with four
people on it is not gated to whoever ran `git init`.

**The teaching library sits beside this document, not below it.** It is organised by topic rather
than by course or semester, so one notebook serves several courses across several years and an
error in it propagates the way a bad rule here would. TAs and students who teach **propose**;
they do not merge.

**If it consolidates observations about student work it is education-record adjacent**, not merely
internal. Keep it private, keep names and rosters out of it, and let that decide visibility before
convenience does. Consolidated observations about students are education-record adjacent even when
no name appears.

#### The published-paper case is looser than it looks, deliberately

The instinct is to lock a paper repo read-only. That is backwards. **A Zenodo DOI is minted against
a tagged release, not a branch**, so the artifact anyone cites is already frozen — locking the
branch buys nothing and costs the ability to publish errata.

    the release    frozen; this is what is cited
    the branch     stays open; corrections land here
    a correction   new tag -> new version DOI; the concept DOI follows it automatically

**A pull request is also the credit mechanism.** Someone who finds a mistake and opens one is
recorded permanently as the author of that change, which an email is not. Merge it, then credit
them in the release notes and `CITATION.cff`. **Locking the branch pushes them back to email, where
the credit evaporates.**

**When a paper repo is genuinely finished, archive it.** GitHub's archive makes the whole repo
read-only and is reversible. It says *this work is complete* rather than *this branch is defended*,
and it belongs after the errata window rather than instead of one.

Which DOI goes in the paper and which in `CITATION.cff`: see Part 5, *The DOI does not need
remembering*.

#### Contributions from outside the organisation are safe by construction

**A fork is their copy. A pull request is a proposal against yours.** With `main` protected and the
author not a collaborator, nothing they do reaches the deployed repo until someone with merge rights
lands it. Public visibility therefore costs **triage, not safety** — and the asymmetry is heavily
one-sided: closing a junk PR takes seconds, while a good one is something you would never otherwise
have received.

So the question is never *“will they break it”*. It is whether the repository should be readable at
all, which is a separate decision with separate reasons.

#### Which is what actually decides the teaching library: split it

Two different things get called teaching material and they want opposite visibility:

    notebooks, code examples, topic material   public. Takes outside PRs; they cost nothing and
                                               occasionally find a real error.
    consolidated observations on student work  private. Education-record adjacent, so no outside
                                               contribution is wanted and none is possible.

**Keeping them in one repository forces the stricter rule onto both** — the whole library goes
private to protect the observations, and the notebooks lose every reader and every correction they
would have attracted. Splitting costs one extra repository and settles the visibility question
honestly instead of by compromise.

Merge rights do not change either way: Jones only, on both.

#### Blocking is access, not protection

Branch protection decides who **merges**. It does not decide who may push a branch at all — that is
repository access, and access is the control for keeping casual contributions out.

    not a collaborator   cannot push a branch. On a public repo may still fork and open a PR,
                         which you are free to close.
    write collaborator   may push a branch and open a PR; protection still decides the merge.
    private repo         not visible at all.

So *“regular students should not be committing here”* is answered by **not adding them as
collaborators**, never by tightening a branch rule.

#### On a free plan, protection is public-repo only

Private repositories cannot be branch-protected without a paid plan. That affects active research,
which is also the case that least needs gating — the people writing it own it. **Do not make a repo
public to gain protection it does not need.**

#### How this is enforced, not merely agreed

`main` is a protected branch:

    every change goes through a pull request      including Jones's own
    only Jones may merge to main                  others open PRs; they cannot land them
    force pushes and branch deletion              blocked

**The merge restriction is the gate — not the approval count.** GitHub lets anyone with read
access submit an approving review and that cannot be turned off, so approvals are set to zero and
made irrelevant. One collaborator approving another's pull request changes nothing, because
approval is not what lands it.

Approvals stay at zero for a second reason: **GitHub refuses to let anyone approve their own pull
request.** Requiring even one approval would permanently deadlock a sole maintainer on their own
amendments.

**Approvals stay at zero; "somebody else read it" does not.** The two are different claims and
only the first is a GitHub setting. Where the table above gives merge rights to more than one
person, **a change is merged by someone other than its author** - not because an approval
authorises it, but because the value of review was never in the count. Where merge rights rest
with one person, that is impossible and the honest position is to say so rather than to
configure a requirement that would deadlock: a sole maintainer's protection is the pull request
as a rate limiter and a record, which is what this section already says it is.

So the pull request is a **rate limiter and a record**, and the merge restriction is the
authorisation. The first is what stops a run of small changes going in one at a time, each one
quietly invalidating the last — which is how most of the errors in this document's own history were
made, and then found.

#### What goes on GitHub, and what stays off public hosts

**GitHub holds code, data and analysis. Notes, outlines, briefs, presentations and drafts live in the lab Drive; the published paper is where the writing becomes public. Public by default otherwise: until the PI decides, keep data that can't be public and anything worth protecting off public hosts.**

**Writing is not code.** In the vast majority of cases, general notes, outlines, briefs,
presentations and paper drafts do not belong in a repository, public or private: a private
repository can become public, and a draft in it then becomes public with it. They live in the lab
Drive. The published paper is where the writing becomes public, and the repository points to it
(its DOI and `CITATION.cff`, Part 5) rather than carrying the manuscript. A request to "save" or
"back up" a draft is met by copying it to the Drive, not by committing it. Drafts already in a
repository move to the Drive the next time someone works in that repository.

- **"The lab Drive" is the SEAR Labs Google Drive.** The PI's institutional OneDrive is his own
  storage; files that do not belong in a repository may also stay there, so a project folder
  already on OneDrive does not move.
- **A repository with no remote** keeps the writing it already holds until it gets one; new
  writing goes to the Drive. The rule guards against a repository becoming public, which a
  local-only repository cannot do by accident.
- **A session kickoff note** (`KICKOFF.md` and the like) is an instruction to a chat, not
  writing: keep it out of git, untracked or excluded, and do not copy it to the Drive.
- **History keeps what a later commit deletes** (Part 1, *Git history is permanent*). When a
  repository whose history holds drafts goes public, publish a fresh repository from its
  current tree instead of rewriting this one. The same applies to a repository already public
  whose history holds drafts; creating the new one and changing visibility are the PI's. The old
  repository stays private and is archived, not deleted.

What does belong, because it is part of the code and analysis: the README; documentation that
explains the code, model or data; `DECISIONS.md` and `CLAUDE_LOG.md` (Part 2c); and figures and
tables the code generates. Teaching repositories (Part 3) are the exception: their written
material is the product.

**Public by default otherwise.** Holding something back is a named exception, not general
caution:

1. **Data that can't be public:** private information, data under licence or sponsor terms, and
   others' unpublished data. These stay off permanently, not until a decision.
2. **Anything worth protecting:** a possible invention (a new method, device or process), or what
   keeps a tool ahead of a copy (data the lab maintains, improvements made after the paper). A
   public repository, talk, poster or preprint is a public disclosure, and disclosure can bar a
   patent: the United States allows a year after it, most countries none. That is the one case
   where waiting is cheap and going public early cannot be undone. The PI decides, case by case.

**When something is worth protecting,** the paper's version goes public, tagged and frozen, with its
methods, validation protocol and benchmark data, which is what the paper promised. Data, updates and
improvements made after it live in a private companion repository.

**Every holdback gets a dated line in `DECISIONS.md`** (Part 2c): what was held back and why, and
who decided. The line says what and why, not how it works, because the log is written as if the
repository were public. Together with the Contributions section's Conceptualization role (Part 1), these lines are the
dated record of who conceived what, which is what any later IP question asks for.
