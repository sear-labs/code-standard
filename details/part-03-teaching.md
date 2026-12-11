# Parts 3 and 7 module: teaching code

*A module of the standard. [`CLAUDE.md`](../CLAUDE.md) holds every rule that applies to every
session, states this module's condition, and quotes its boxed rules. This file holds the rules for
that condition, with their reasons.*

**Read when** the change touches a notebook or text that students read.

---

## Part 3 — Archetype T: code meant for instruction

### The rule

> **The top of a teaching notebook is step-by-step. The bottom may be
> streamlined.**

Good production code hides repetition; that is what it is for. But **abstraction
hides exactly the thing the student came to learn.** So: a chunk of code carrying
one step, with markdown above it saying what it does and why. The tidy version
with the functions and loops comes later, clearly labelled, after the reader
already knows what it contains.

### Why, in increasing order of importance

1. **A function is a promise that the details don't matter** — true for a working
   engineer, false for a learner. `results = run_model(config)` teaches one line.
   The eight decisions inside are invisible, and invisible decisions cannot be
   questioned, adapted or debugged.
2. **Students cannot debug what they have not seen assembled.** The common failure
   is not "my code broke," it is "my code ran and I don't know if the answer is
   right." Someone who typed each component knows where to look.
3. **The steps are the content.** In a modelling course the sequence *is* the
   syllabus. Wrapping it in `build()` does not compress the lesson, it deletes it.
   The student ends the term able to operate a tool and unable to build one.

### Do

- **One idea per cell.** If you can't write a one-sentence heading for a cell, it
  is doing two things — split it.
- **Markdown above every code cell**, saying what it does and, where there's a
  choice, why this choice.
- **Name the argument that matters.** When one keyword carries the concept, say so:
  *this one flag is the difference between a dry run and a real one.*
  Students skim code; they do not skim a sentence that says "this is the important
  line."
- **Print something after each step** — the shape of a table, the number of rows,
  the value of a parameter. Evidence, not decoration. It turns a silent cell into
  a checkpoint.
- **Ask for a prediction before every solve or fit.** *Write down what you expect
  before you run this.* A result the student had no expectation about teaches
  nothing, because there is nothing for it to contradict.

### Don't

- **No function definitions in the teaching section.** None. If you need one, you
  are either past the teaching section or the step should be a cell.
- **No loop that hides a decision.** Looping over years to build a table is fine.
  Looping over technologies whose parameters each have different reasoning is not
  — write them out.
- **No configuration dictionary at the top** that the rest reads from. It looks
  tidy and it makes every subsequent cell a lookup rather than a decision.
- **Never put the abstraction before the thing it abstracts.**

This is not a house preference. It is the **expertise reversal effect**: guidance that helps
a novice becomes redundant, and then actively harmful, as the learner's own schema forms.
Worked examples beat unguided problem-solving for novices and the advantage reverses with
expertise - which is exactly why the streamlined version belongs at the bottom rather than
nowhere, and why a style guide written for working engineers is correct for its reader and
wrong for this one.

### The inversion — check for this first

A notebook opens with a large helper function, then follows it with a beautifully
narrated walkthrough of the same material. The narration is good; its *position*
is wrong. The student met the abstracted version before the thing it abstracts.

**The fix costs no new content** — you are reordering cells, not writing. Measure
it: *where does the first function longer than ~8 lines sit, as a percentage of
the way through?* Under ~50% and there is an inversion.

### When to wrap, and how to do it honestly

Wrapping is not forbidden; it is *sequenced*. You wrap when the notebook needs the
same thing several times and the reader has already seen the parts. Three
requirements:

1. **An explicit heading.** "Now the streamlined version." The reader should know
   they've crossed from learning into convenience.
2. **A sentence saying why now.** *We are about to run this a dozen times at
   different sizes, and you have built every one of these components by hand.*
   Without it the wrap reads as a style inconsistency.
3. **A check that the wrapper reproduces the hand-built result.** See Part 4 —
   this is the requirement people skip and it is the one that earns the wrap.

---

### Leave room — the companion rule, for the prose around the code

*Everything above is about the code. This is about the writing around it, and it
matters as much.*

> **A teaching notebook sets up a discussion. It does not hold one.**

If the material states its own conclusions, the class period has been spent before
it begins. The student arrives having been told what to think about the result, and
there is nothing left to say about it out loud. So: build to the question, pose it,
and stop.

**Do not write these:**

- *"This is the part that is actually graded."* The rubric says what is graded.
- *"This is what sinks first-year solar business cases."* That is the finding. Ask
  instead which assumption moved the answer most.
- *"That is not a bug — it is the most useful result here."* This tells the reader
  how to feel about a number before they have thought about it. Ask what would have
  to be true for it to happen.
- *"Ten percent means your day selection is wrong."* Ask whether the error is in the
  selection or the data, and how they could tell.
- *"What you should take from this,"* followed by bolded conclusions. That is a
  lecture wearing a list.

**Distinguish a derivation from a punchline.** Showing *how* an $80 price arises from
two $40 generators is content, and belongs in the notebook. Announcing that it is
"the single most counter-intuitive number in the course" is a line the instructor
should get to deliver.

**Keep the example minimal.** The reader should think *"oh, it looks like this"* —
not read every branch of possible logic, every failure mode, every this-goes-wrong
warning. Show the shape once. One rewritten example went from 55 cells and 3,558
words to 17 and 514, and taught more.

**Finish what you ask for.** If the assignment asks for a diagram, the worked example
draws the diagram. An example that stops short of the deliverable is where the student
most needed to see the shape.

**Match the reader's scale.** Students model the thing in front of them — a car, a
house, one plant. An example at national scale is the wrong thing to imitate, and it
buries the unit conversions that are half the lesson.

**Use placeholders, not answers.** Give a starting bracket and ask the student to
substitute their own values and cite them. The range is the teaching; the citation is
the grading.

**This rule and the "predict before you run" prompt are the same instinct.** Both
refuse to hand over the answer before the reader has formed one. A prediction prompt
does it for a number; leave room does it for the interpretation.

---

### Accessible to the student who cannot see the figure

**This is a legal obligation, not a courtesy, and it has a date.** A public university is a
Title II entity, and the DOJ's 2024 rule makes WCAG 2.1 Level AA the standard for web content
a covered entity provides or makes available — course material included — from **26 April
2027** for entities serving 50,000 or more. A public repo with a hosted-notebook badge is web
content the university makes available. Nothing about it being a notebook exempts it.

**The three rules above create most of the exposure, so they are where the remedy goes.**
*Ship it executed* commits every rendered figure. *Print something after each step* fills the
notebook with output. *One click, no install* makes it public. None of those is wrong; each
of them ships something that has to be readable by someone who is not reading it with their
eyes.

    every committed figure        carries a text alternative saying what it SHOWS, not what
                                  it is. "Cost falls steeply to about 40 units and is flat
                                  after" - not "line chart of cost versus units."
    every figure that MATTERS     also has its numbers reachable as text or a table. The
                                  reader who cannot see the plot should not have to take the
                                  claim on trust, and this is the same requirement as "every
                                  number in the prose comes from a run", pointed the other way.
    colour                        never the only carrier of meaning. Add markers, line styles,
                                  direct labels. Avoid red/green, green/brown, green/blue and
                                  blue/grey together.
    markdown headings             a real hierarchy, in order, never skipping a level. The
                                  heading structure IS the navigation for a screen reader,
                                  which is why "one idea per cell with a heading above it"
                                  was already the right rule for a second reason.
    link text                     says where it goes. Never "click here" or a bare URL.
    any video or recording        captioned.

**Alt text is a one-sentence cost at authoring time and a project in retrospect.** The
teaching library is organised by topic so one notebook serves several courses across several
years, which means an inaccessible figure is inherited by every course that draws on it. The
library's structure concentrates the remediation exactly as it concentrates the error.

> **Write the alternative text in the same cell as the plot, at the moment you write the
> plot.** A checklist item that says "add alt text before shipping" is a requirement living
> in prose, and Part 6 says those have already failed.

- [ ] **Every committed figure has a text alternative**, colour is not the only carrier of
      meaning, and the markdown headings form a hierarchy that does not skip a level.

---

## Part 7 — Auditing an existing set of notebooks

Measure, don't estimate. These are the checks that pay, roughly in order:

| Check | How | What "good" looks like |
|---|---|---|
| Does it run? | Execute every notebook in a fresh kernel, `allow_errors=True` | 0 errors; record the wall time |
| Prose vs output | Every number in markdown against the executed outputs | 0 unexplained mismatches |
| Duplication and drift | Hash each function body, group by name across files | 0 names with >1 version |
| The inversion | Position of the first function >8 lines, as % through | no big function before its narration |
| Orphan cells | Code cells with no markdown immediately above | 0 |
| Cell length | Longest cell, in lines | readable without scrolling |
| Predict prompts | Count per notebook | ≥1, before the first result |
| Reproduction asserts | Count per notebook | ≥1 (the Part 4 assertion) |
| Pinning | Unpinned installs; interpreter version vs what ran | 0 unpinned; metadata matches reality |
| Seeds | Set and printed wherever anything is stochastic | all |

Two of these are worth keeping permanently as CI tests rather than running once:
**the prose-number check** and **the duplication check**. They are the two failure
modes that recur, and both are invisible until someone looks.
