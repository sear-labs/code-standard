# Part 12 module: working alongside other sessions

*A module of the standard. [`CLAUDE.md`](../CLAUDE.md) holds every rule that applies to every
session, states this module's condition, and quotes its boxed rules. This file holds the rules for
that condition, with their reasons.*

**Read when** another session, subagent, worktree or unattended process shares the work, or a
search, scrub or rotation result is reported.

---

## Part 12 — Working alongside other sessions

### The branch rule — it is actually a WORKTREE rule

**A branch alone does not help. It makes things worse.**

Two chats in one folder are in one working directory. Branches do not change that — there is still
exactly one set of files on disk. If chat A runs `git checkout other-branch`, every file in the
folder changes underneath chat B mid-task, and B has no idea. That is worse than no branching.

**A worktree is what actually isolates them.** It gives each chat its **own directory** *and* its
own branch, backed by the same repository:

```bash
git worktree add ../project-figures figures-work
```

Now chat A works in `project/`, chat B works in `project-figures/`. Different folders on disk, so
they physically cannot overwrite each other. Same repo underneath, so you merge normally when done.
Claude Code has this built in — a chat can enter a worktree and work isolated.

**Rule:** parallel writers on one project → worktrees, never branches-in-one-folder.

#### Two corollaries, both learned on 2026-09-03

**Absence of revision is weak evidence. Evidence of use is strong.** Asked whether a teaching rule
was still current, "nobody has edited the file since" barely answers it — a rule can sit unrevised
because it was abandoned. What settled it was finding three commits over the following five hours
whose messages were the rule being enforced. *Look for the thing being used, not for the absence of
someone changing it.* The second is falsifiable; the first is not.

**State your normalisation before quoting a hash.** Two sessions compared the same file and
quoted different md5s — one hashing raw bytes, the other CRLF-normalised. Both were correct; the
files were identical. On Windows the gap is exactly one CR per line, which for a 630-line file is
630 bytes:

```
raw bytes       32,436 B   md5 cd02e41f63d4
CRLF-normalised 31,806 B   md5 db1eda85607d
```

Neither number is wrong and neither is comparable to the other. **A hash quoted without its
normalisation is not evidence** — and two sessions trading mismatched hashes for one file is exactly
what reads as drift later. Say which you used, or quote line counts, which do not vary.

**Check whether you can answer before saying you cannot.** A session asked this one for git history
on the grounds that it "could read the file but not its history" — while working in a git repo, which
it had already run `git log` against earlier in the same session. It had the tool, had used it there,
and still framed the question as out of reach. The same shape as every other error here: **a
conclusion that felt settled and was never tested.** Before handing a question off as unanswerable,
spend one command finding out.

#### A third corollary, 2026-09-04 — test the probe before you trust a clean result

Stated in Part 6, *Test the probe before you trust a clean result*.

#### A fourth corollary, 2026-09-04 — never conclude from sanitized output

Checking whether a credential was in a repo's history, the output was piped through a redactor so
no secret would print. It came back `WLSACCESSID: "<REDACTED>"`, which was read as a live value.

**That `<REDACTED>` was the redactor's own output.** The text underneath was a placeholder reading
`REDACTED-CREDENTIAL-ROTATED` — the scrub had already run. The sanitizer had destroyed exactly the
information the conclusion depended on.

Every other failure in this section is a broken tool returning **nothing**. This is the mirror
image: an intact tool returning **something**, where the something was manufactured by the safety
measure.

> **Redact for display. To decide, ask a question whose ANSWER is safe to print** — a count, a
> boolean, a length, a match against a known-safe placeholder. `grep -c "REDACTED-CREDENTIAL-ROTATED"`
> returns `3` and leaks nothing.

#### A fifth corollary — a key that is nearly unique is not an identity

A hash, a basename, a project name or a folder's pattern identifies *almost* every case, and the
exception is silent: the lookup resolves, the filter runs, the move is skipped, nothing raises.
Measured in one reorganisation: notebook checkpoints guarantee MD5 twins, so a hash lookup
returned the wrong file; a project name that was also a category and a substring of three
siblings made a `not in {...}` hold-out cover one case of four, and 224 files moved; two parent
folders with the same basename caused 145 files to be skipped. Elsewhere, a content hash grouped
every empty file as a duplicate of every other.

**Verifying what you did cannot find this.** All 224 moves verified perfectly: the question was
never whether they landed but whether they should have been attempted. **Check the selection
with a different kind of evidence than made it.** Resolve an exclusion to an explicit list of
full paths and print it; key on the full relative path, not its last segment; use hash and name
together, since each fails on the other's inputs; test a permission by attempting the read, not
by the shape of what is missing. Before a delete, use the store's own identifier, which on a
sync service is the file id and the only key that is actually unique.

### A scrub and a rotation are two claims with two kinds of evidence

A note once read: *"scrubbed from all 29 commits and the credential rotated."* Every clause true but
one, and the true clauses made the false one credible. The scrub had run; the rotation never had, and
the key stayed live in shared storage for a further day.

**They are not degrees of the same remedy.** A scrub changes what a repository *shows*. A rotation
changes what the credential *does*. Only the second closes an exposure, and no amount of history
rewriting un-exposes a key that has existed in a working tree.

> **Record them as separate items with separate evidence, never in one sentence.** A scrub produces
> a diff you can point at. A rotation produces an **authentication failure** you can point at. A
> rotation claimed with no failed auth behind it is an assertion, not a finding.

What let it stand for a day: the machine's own credential pair was a *different* pair, and it was
dead. **From inside a folder, a key that has stopped working is indistinguishable from one that was
rotated.**

And the reason this matters more than an ordinary stale note: **a false all-clear is worse than no
note.** Silence invites a check. "Rotated" forecloses one.


### When to use a subagent

The decision rule. A subagent's context is sealed from yours.

**The one-line test:**

> **Spawn when the search is wide and the answer is narrow, and nothing gets written.**

Everything else follows from that. A subagent's context is sealed off, which is why a 154,000-token
exploration can cost the parent 2,000 — and why the subagent cannot know anything you did not type
into its brief.

#### Spawn

- **Wide search, narrow answer.** "Find every copy of the Code Standard across Documents" —
  thousands of files read, one paragraph back. This is the archetype.
- **A long self-contained investigation** with a clear question and a bounded scope.
- **Parallel independent characterisation** — "summarise what each of these 20 folders contains",
  three at once.

Prefer the **`Explore`** type for pure lookup. It is read-only, which removes the main hazard by
construction rather than by instruction.

#### Do not spawn

- **When you could do it in a few tool calls.** Briefing costs more than the work.
- **When the task needs what you already know.** Every fact must be re-serialised by hand. If the
  briefing would be longer than just doing the job, spawning has already lost.
- **For anything that writes to shared state.** A cold subagent is, by construction, the last thing
  that could know another session owns that folder. To write into someone else's folder, **message
  the owning session.**
- **For anything irreversible** — GitHub, DNS, Netlify, credentials, publishing. Not because
  subagents are careless, but because the safety mechanism on those actions is *confirming with
  Jones*, and a subagent reports to its parent, not to him. Spawning removes the human from the loop
  precisely where the loop matters.
- **When you would need three rounds.** That is a session, not a subagent.

#### The rule that outranks the others

**A subagent's report is a claim, not a result.** It is exactly the shape of success signal that
*Verify the outcome, not the step* warns about — confident, summarised, and produced by
something that cannot see its own blind spots. Verify the parts you will act on, the same way you
would verify a peer's message.

### An unattended process reports; it does not write

A scheduled or overnight run has nobody watching it, and that changes what it may safely do.

**The safety mechanism for a write is a person who can see the result and undo it.** At 3am there is
no such person, so a wrong write stays wrong until someone stumbles on it — and **a scheduled
session cannot be stopped by the session that scheduled it.** It is not a subagent: no parent, no
stop signal, no control channel. It is an independent session that happened to be started by a
timer, and killing it means the user doing it by hand.

So an unattended run gets **read access and produces findings**. A supervised session acts on them.

Learned from a reconciliation task given write authority and told to commit and push. Its prompt did
guard the one-writer problem — check for live sessions first, downgrade to read-only if any are
found — but **that protects against collision, not against the two things that actually happen when
nobody is watching: hanging, and being confidently wrong.** It hung mid-turn for six hours and had
to be killed from the sidebar. It wrote nothing, by luck rather than by design.

**A subagent is not the alternative.** A subagent lives inside its parent's turn and cannot exist at
3am, which was the entire requirement. The choice is never subagent versus scheduled task — it is
what authority the scheduled task is given.

#### For work at this scale specifically

Inventory jobs across many folders are the good case: wide read, narrow answer, no writes. The
GitHub, DNS and Zenodo work is the bad case, all of it irreversible and all of it needing
accumulated context.

**Peers and subagents are not substitutes.** A peer session catches what you did not think to ask,
because it has its own context and arrived from somewhere else. A subagent answers exactly what you
asked, cheaply, and will never volunteer that the question was wrong.

---

### A check that runs before you write, not after

Every rule in this section is about noticing that a thing you believed is false. Most of
them were learned after the fact. A session-start check moves that discovery to before the
first write, which is the only point where it is free.

The check runs on session start, in the session's own directory, and **prints nothing when
the repository is healthy** — its output becomes session context, so silence is the correct
result and noise trains the reader to skip it.

    no .git at all              exit silently; not every folder is a repo
    remote unreachable          WARN and proceed - offline, timeout and a dead remote are
                                indistinguishable from here, and none of them is a reason
                                to refuse to work
    confirmed behind            BLOCK - this is the only case where the local state is
                                known wrong
    no remote configured        LOUD EXEMPTION - never a silent pass. A repo with no remote
                                is the case most likely to have no backup at all
    detached HEAD               report; nothing can be compared to a remote from here

**Warn on unreachable, block only on a confirmed "behind."** One rule then covers the slow
remote, the deleted remote and the aeroplane, with no timeout threshold to tune — and
tuning a threshold is how a check acquires a case nobody has tested.

**A repo with no remote must report, not pass.** That is the case the pointer treatment
above creates deliberately, and a silent pass there would hide exactly the repositories
whose backup situation is least automatic.

### Traps, each one a check that agreed with itself

Every entry below produced a confident wrong answer, and in each the tool reported success.
They are recorded individually because the general rule — *verify the outcome, not the step* —
did not stop any of them from happening; naming the specific shape is what does.

The traps that are shell, git or language facts are recorded in [`HISTORY.md`](../HISTORY.md). The
two below stay here, because each is a rule with no other home.

#### An idle session still holds its working directory

An assistant session keeps a live process per session, indefinitely. The operating system
pins that process's working directory, so the folder **cannot be renamed or deleted** while
writes *inside* it still succeed — which makes it read as a permissions problem rather than
a lock. On Windows the error is `Device or resource busy`.

Archiving the session stops the process and releases it; closing its window does not.
**Before any folder-wide move, list the sessions and their working directories.**

#### "No trace" requires enumerating replicas, not deleting the visible copy

A backup exists to be redundant, so by construction there is more than one. Deleting the
copy in front of you removes **redundancy** and leaves the **content**, while producing a
report that says the content is gone.

Measured: a credential was found in one commit of a bare mirror. The mirror was deleted and
the value searched for across every tree on that machine — zero hits, reported as removed.
A second machine held its own copy of the same mirror, which the deletion had just promoted
to the only copy of that history anywhere. The search was correct and the conclusion was
false, because the search's scope was one machine and the claim's scope was all of them.

**Before reporting that something is gone, list where it could be.** Other machines on the
account, bundles, mirrors, the sync service's own trash, and any transcript that quoted it.
A count of locations checked belongs beside the count of hits.
