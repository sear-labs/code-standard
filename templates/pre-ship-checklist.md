# The pre-ship checklist

*Moved verbatim from the standard's Part 10. Copy it into the project and tick it there. Where an
item and the standard disagree, the standard governs: its Parts hold each rule and its
reason.*

Before a teaching notebook goes to students:

- [ ] Zero function definitions above the "streamlined version" heading.
- [ ] Every code cell in the teaching section has markdown above it.
- [ ] Longest teaching cell is short enough to read without scrolling.
- [ ] At least one "predict before you run" prompt, before the first result.
- [ ] Any wrapper appears *after* the narration, with a reproduction check.
- [ ] The Part 4 agreement assertion is present and passes.
- [ ] Instance tables loaded from one shared file; knobs written out inline.
- [ ] The package takes the data as an argument, so a reader's edit keeps the
      assertion green.
- [ ] Runs top to bottom in a fresh kernel, on a clean machine, with no local files.
- [ ] Shipped executed — outputs and figures committed.
- [ ] Every specific number in the prose came from that run, not from memory.
- [ ] Deliberate blanks fail with a message, not a traceback.
- [ ] Seeds set and printed wherever anything is stochastic.
- [ ] Dependencies pinned with upper bounds; kernel metadata matches what ran.
- [ ] **Branch checked before the first push** — every badge and install URL names the branch the
      repo is actually on. Free to fix now; a live rename later.
- [ ] **Repo name confirmed** — it freezes every badge and install line; a rename does not redirect
      what has already been copied out.
- [ ] Each of the two above enforced by something that **fails**, not by a line in the README.
- [ ] **The badge was clicked** — or its equivalent run: a fresh clone from GitHub, into a clean
      environment, every cell executed. Compiling and a green suite do not cover this.
- [ ] No `capture_output=True` that prints only one stream.
- [ ] **Every guard has been watched to fail** — defect injected, check red, restored, check green.
