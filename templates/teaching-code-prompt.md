# The prompt block: teaching-code style

*Moved verbatim from the standard's Part 10. Where it and the standard disagree, the standard
governs: its Parts hold each rule and its reason.*

Paste this into a chat when asking an assistant to write or revise teaching code.

> **Teaching-code style — follow this exactly.**
>
> Write the top of the notebook step by step, not abstracted. One idea per cell,
> with a markdown cell above each code cell explaining what it does and why.
> **No function definitions and no loops in the teaching section** unless the loop
> is genuinely mechanical repetition of an identical step. Print something after
> each step so the reader can see it worked.
>
> Where a single argument or line carries the concept, say so in the markdown
> explicitly. Before any solve, fit or simulation, add a one-line prompt asking the
> reader to predict the result first.
>
> If the notebook needs the same construction several times, you may add a
> streamlined version **at the bottom**, under a heading that says so, with one
> sentence explaining why it is being wrapped now.
>
> Do not put a helper function before the narrated walkthrough of the same
> material. If one already exists there, move it to the bottom — or, if the project
> has a package, move it out of the notebook into the package.
>
> **If a package holds the same model, the notebook's last cell must import it,
> run the same case, and assert the two agree to a tolerance the computation actually
> supports.** Deliberate
> duplication is fine; deliberate duplication with nothing comparing the copies is
> how a fix gets applied in three places out of four.
>
> **Split the numbers into tables and knobs.** A knob is a scalar carrying a
> concept — a rate, a count, a limit, anything the narration explains or invites
> the reader to change. Knobs stay written out in the cell, and the notebook hands
> them to the package explicitly, so the assertion already covers them. A table is
> instance data — many entries, indexed by the model's sets, named nowhere in the
> prose. Tables live in one file both the notebook and the package read, because
> if each types its own copy a failed assertion cannot distinguish a typo in the
> data from a bug in a constraint. Load the table, render it, and then print the
> dictionary form so the key — `gen`, `(stage, region)`, whatever the model looks
> values up by — is explicit rather than implied by punctuation. Have the package
> take the data as an argument and never re-read the file, so a reader's edit
> flows into both the hand-built model and the check and the assertion stays
> green. Then add a commented-out worked example of overriding one entry.
>
> Every specific number in the prose must come from actually running the code, not
> from memory. If the prose names a particular outcome, check the answer is unique
> — where several answers tie, different libraries or seeds produce different results
> and the text is wrong for some readers. Break the tie with a real effect rather
> than vaguer prose; where the degeneracy is structural, assert the invariants and
> teach the degeneracy.
>
> The notebook must run top to bottom on a clean machine with no local data files:
> fall back to generated data with a loud message saying the fallback is not an
> acceptable submission. Where the reader must make a choice, raise an explanatory
> error rather than letting it crash with a `NameError`.
