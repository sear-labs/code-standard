# Part 2 module: Archetype P, a published model reimplemented

*A module of the standard. [`CLAUDE.md`](../CLAUDE.md) holds every rule that applies to every
session, states this module's condition, and quotes its boxed rules. This file holds the rules for
that condition, with their reasons.*

**Read when** a published number came from code being replaced.

---

## Part 2 — Archetypes

**P — Published model, reimplemented** *(the result exists; the code that made it is being replaced)*

**Publishing an Archetype A repository does not make it P.** P requires an original in another
tool that produced the published numbers and is now being replaced. Code written in Python from
the start has no such original: when it is published it stays A and takes the journal-and-year
suffix, a tag and a deposit. It becomes P only if someone later reimplements it.

Archetype A, plus a preserved original and the machinery that keeps the two honest. Reach for
it whenever a published number was produced by code you are now replacing — a GAMS model
rewritten in Python, an R reporting layer rewritten in Python, or a folder of loose scripts
being packaged.

#### The rule: one working language, and the original is archived rather than maintained

> **Everything that produced the published result is preserved verbatim. Exactly one
> implementation is maintained, and it is Python.**

This applies on **both sides of the pipeline**, and forgetting the second side is the common
error. A repo that ports its GAMS model to Python and leaves the analysis in R has not
reduced the number of languages a reader must have — it has moved the barrier from the model
to the figures.

> **Port the model *and* the reporting — but the test is the stage, not the file.** A
> stage a reader must re-run is ported. A stage that ran once and committed its output is
> archived, whatever language it is in. That is the test the archived original already
> passes: GAMS is tolerated not because it is a model, but because nobody runs it again.

**Three questions decide it, and none of them is the language:**

    must a reader re-run it?         re-run -> port.  runs once -> archive, and freeze it
                                     with the rest of the archived original
    does it compute a REPORTED       yes -> its output is committed cleaned output, and
      quantity?                      something must verify it. This holds either way; it
                                     is what makes archiving the producer safe
    does it generate model INPUTS?   yes -> port regardless. RNG streams do not cross
                                     languages: a seed set in R is unreachable from
                                     Python, so the reproducibility claim would span two
                                     implementations with nothing able to bridge them

**A free language is not automatically fine, and a proprietary one is not automatically
fatal.** Where a stage must be re-run, a second toolchain is a second thing to pin, lock
and prove on a clean clone, and Part 1 rule 3 applies to it in full — the cost there is
maintenance, not access. Where a stage runs once, neither cost is paid. Say which one you
are paying rather than reasoning from the language's licence.

**Measured 2026-09-11**, on the two repositories that set the boundary. One R layer read
raw GAMS output from restricted workbooks, derived nine reported quantities, and persisted
them only into an R workspace image. No *reader* can run it, because neither the inputs nor
the image is distributable. It was archived. Another R "reporting" directory turned out to
hold a Markov chain generating model *inputs*; a reader must re-run that, and it was ported.
The language was the same in both cases and decided neither.

> **"No reader can run it" is the claim. "Nobody can run it" is not, and this document said
> the second for several hours.** The archived layer was then re-run by its author, from a
> private drive, and reproduced the published figures. That does not weaken the archive
> decision — the test asks about a reader — but the reason originally given was false, and
> false in the direction that flatters the decision. **State the test, not a convenient
> stronger version of it**, and be suspicious when a rule's justification is easier to say
> than the rule.

**Archiving is a decision about a stage, not a certificate about its condition.** The layer
above still had three genuine defects — it parsed raw solver output instead of a cleaned
tier, it committed no cleaned output, and it was a notebook where a figure stage wants a
script. None of those is named by a language rule, and all three survive the decision to
archive. A language rule was about to be used to catch them, and would have prescribed the
wrong remedy: porting 2,776 lines no reader will execute, while leaving the raw-parsing and
the missing cleaned tier exactly where they were.

**The archived stage's OUTPUT still has to be committed, and that is what makes archiving
safe rather than convenient.** Extracting those aggregates from the workspace image took one
script and produced 31 tables at 126 KB, after which the paper's own numbers were checkable
with no R, no solver and no restricted input. Archive the producer; commit what it produced.
An archived stage whose output is not committed has not been archived, it has been
abandoned.

    model-gams/ or archive/       the original, verbatim, never edited, never maintained
    src/<pkg>/                    the maintained implementation
    a test                        fails if an archived file changes

**"Archived" is not "deleted".** The original is the only evidence of what produced the
published numbers, and it is often the only thing that can still be run against them. Keep it
in the repository, not in a folder somewhere.

**"Archived" is also not "maintained".** Do not fix bugs in it. A correction goes in the
Python implementation and the divergence gets recorded, because the original's job is to say
what the paper did, not to be right.

#### Nine stages, one direction

Archetype A's three data tiers become nine named stages, because this archetype has two of
everything and "input, interim, output" stops distinguishing them.

    input raw            whatever the original read, wherever it lives
    clean-up code        may require the original's tool; runs once
    cleaned data         open, plain-text. COMMITTED - see below
    model files          the archived original AND the maintained implementation
    raw output           the original tool's output. Gitignored
    clean-up output code
    cleaned output       tidy, long-format. COMMITTED - this is what everything reads
    analysis code        .py, not notebook - or archived with the original it
                         belongs to, where a reader never re-runs it. The stage
                         test above decides which; a stage that generates model
                         inputs is ported even when it looks like reporting
    figures              regenerated by a script, never by running a notebook

**Stages may be empty, and the list is not nine required directories.** Where the original
already reads open plain-text there is no clean-up code and no separate cleaned tier; the
stage exists to be named as absent rather than to be manufactured.

**Two of these are committed generated files, and both are deliberate exceptions to Part 1
rule 5.** Cleaned *data* is committed because regenerating it may require the tool it exists
to remove — the usual reasoning runs backwards. Cleaned *output* is committed because without
it nothing in the repository works from a clean clone. Verify that by cloning and running,
not by reasoning: in one repo the suite passed on a clone that had no data at all, because
notebooks are not executed by the suite.

**Figures read cleaned output, never raw.** A figure that parses the original tool's report
is re-implementing the clean-up stage, and the second copy is the one that drifts. One such
format had already dropped 19% of a comparison silently, by carrying a *varying* number of
index columns where a reader assumed a fixed one.

#### Four artifacts, and what each may claim

| | needs | claims |
|---|---|---|
| the archived original | its own tool | produced the published result |
| the implementation | a solver | reproduces it |
| verification notebook | **no solver, no licence** | the published result is correct |
| example notebook | a free solver | the implementation runs and behaves |

**Keep the two claims apart — the claims, not necessarily the files.** One notebook may
carry both if the sections are separated, but the verification path must not *import* a
solver: a licence-free claim made in a file that fails at import for someone without a
solver is not licence-free. Two files is the simplest way to guarantee that; one file works
if the solver import is confined to the cells that need it. A reduced instance cannot reproduce a full-horizon result and must not be
presented as trying — stamp the reduction **into the image**, not into markdown beside it,
because a chart gets screenshotted into a slide and the caption does not follow it.

**Stamp a genuine subset. Do not stamp an exact reduction.** Smaller is not the same as
approximate, and marking an exact result "reduced" is a false warning. Where structure
collapses the instance without changing its answer — one model went from 704,002 variables
to 37 with integer weights, agreeing with the full model to $0.09 under a test that asserts
it — the figure is of the real result and should not carry a caveat it does not deserve.

**Where the whole model fits in the example notebook, it should carry the whole model.** The
overlay of a run against the published one is then not a reduction-honesty device but the
affordance that lets a reader change a parameter and see what their change did.

#### Reconcile on the objective, never on the solution

Two implementations of one model agree on the objective. They will **not** agree on every
variable, and demanding that manufactures failures. Degenerate problems have alternate
optima: in one measured case cost and capacity totals reproduced exactly while dispatch
differed by 9–22% on two variables that nothing constrained and nothing costed — the optimum
simply did not determine them.

**Where the original can still be run, reconcile against it. Where it cannot, reconcile
against the published numbers** and say which you did.

**State the surviving residual in the repository.** An unexplained residual is
indistinguishable from an unfound bug.

**Read objectives from the solver's own binary output, not from a printed report.** One
report writer emitted two decimals, which is enough to hide a real disagreement *and* enough
to manufacture a fake one.

**A status is not a feasibility guarantee.** `OPTIMAL` has been observed alongside a primal
residual three orders above the solver's own promised tolerance. **Read the residual, not the
status word.**

What to do with it depends on the model, and the two measured remedies are different:

- **Scale the residual** by the largest constraint-matrix coefficient, where the model's
  quantities are commensurate. Measured on a model whose matrix spans `[1e-06, 1e+06]`: a
  residual of 2.1e-07 absolute is 1.95e-13 relative, i.e. machine precision.
- **Do not scale where a small physical quantity feeds a nonlinear response.** A tolerance
  that is negligible against a $2.2M objective can be enormous against a 0.022 cm water
  balance that drives a yield curve — scaled at 1e-8 it would have admitted ~$1,300 of error
  on quantities asserted to $2. There, **clip the returned point back inside the feasible
  region and re-price it**, which makes the reported value feasible by construction and a
  lower bound. Measured cost of the repair: $1.48 per solve.

An **absolute** threshold is wrong in both cases: one such gate rejected 87 of 91 correct
solves whose relative violation was 4e-10.

#### When the reimplementation crosses languages

These apply only where the original is in another language. Where it is not — packaging loose
Python — skip this section; the rest of the archetype still holds.

**Grep the source for variable BOUNDS before believing a port is complete.** Walking the
equation list is not sufficient and cannot be: bounds are not equations. One model carried 107
equations and exactly one bound — `ProductionByTechnology.fx(...) = 0` among the variable
declarations — and omitting it left the objective 1.70 low on 72,412. Too small to notice, far
too large to be arithmetic, invisible to a check that diffs equations. Sweep `.fx` `.up` `.lo`
in GAMS, `setLB`/`setUB` elsewhere, and **scope the sweep to the files that produced the
published result** — one session's first attempt globbed a `superseded/` folder and reported
bounds from an abandoned variant.

**The sign of a discrepancy says what kind of bug it is.** Too low on a minimisation means
under-constrained: a missing restriction, not a wrong coefficient. That turns "search
everything" into "search for something that restricts".

**A real bug that explains nothing is a trap.** A genuine transcription error, correctly
fixed, moved that objective by exactly zero because the constraint was not binding. Finding it
nearly ended the search.

**"Positive variable defined by an equation" constrains nothing unless the defining expression
can go negative.** Five equations in one model read as constraints and were inert.

**Porting an ANALYSIS layer is not porting a model, and two things differ.** A model port
reconciles on the objective; an analysis layer offers no such number, so **the acceptance
test has to be invented** - exact agreement for tables, and a *distributional* comparison
where a generator's individual draws are unrecoverable. And **check whether the "reporting"
layer contains a generator**: one three-file R reporting directory turned out to hold a
Markov chain producing model *inputs*, which is stages 1-3 and not stage 8, and changes its
acceptance test entirely.

**Formatting round-trips can be load-bearing, and they fail as an empty join rather than a
wrong number.** R's `as.character` prints the shortest form within 15 significant digits, so
a committed input holds exactly `26.67` where the product is `26.669999999999998`. A port
computing the exact value matches *nothing*, and the symptom is a join returning no rows -
which reads as a missing file rather than as a precision difference. Models rarely serialise;
analysis layers do little else.

**The reimplementation is usually smaller, and that is not an approximation.** Modelling
languages generate variables over the full cross product of their index sets, and most of it is
structurally empty — measured, 51 of 765 pairs — so a faithful port built 1.56M variables
against the original's 18.76M for identical mathematics. **Do not report the two sizes as if
they were the same measurement.**

#### Boundaries — where this archetype stops applying

Write these beside the rules, or the archetype gets used where it does not fit.

- **Shipping the model as `.mps`/`.sol` dies above roughly 2M nonzeros.** Flat formats run
  about 50 bytes per nonzero against a 100 MB hosting limit. Below that, ship them and verify
  row by row; above it, reconstruct the objective from its cost components instead — weaker as
  proof, better as explanation. One model's would have been 3.4 GB.
- **"Runs for everyone" requires a free solver for the problem class.** True for LP, marginal
  for MIP, false for MINLP. A size-limited licence is **not** the fallback: one vendor's
  bundled licence caps at 2,000 variables where the smallest useful reduction of a real model
  was 4,726. Verify the cap by **solving**, not by declaring variables — that vendor enforces
  it at optimize, so a probe that only declares reports success under a licence that then
  refuses the real build.
- **Committed cleaned output assumes it stays small.** Around 10 MB is comfortable. Above
  that the pattern survives by **committing a different layer**, not by being abandoned: one
  repo's tidy per-run detail is 68 MB, and it commits the summary tables (a few KB) plus
  twelve frozen instances (164 KB) and regenerates the bulk. A clean clone still works,
  which is the property that actually matters. Compressing or subsetting is the other route.
- **The archived original is frozen only once the work is finished.** For a paper repo that is
  right, and a test should enforce it. For active research the original *is* the working copy
  and freezing it is wrong.
- **Presentation choices do not travel.** Splitting an objective into named parts helps where
  one summation spans millions of terms and hurts everywhere else. Mark such choices as local
  when you make them.
