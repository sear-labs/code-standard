# Part 1 module: credit and authorship defaults

*A module of the standard. [`CLAUDE.md`](../CLAUDE.md) holds every rule that applies to every
session, states this module's condition, and quotes its boxed rules. This file holds the rules for
that condition, with their reasons.*

**Read when** a paper, poster, report or release names its authors or contributors.

"PI" means the lab director who conceives and supervises the work. The Contributions section
(Part 1, *Every repository says who did what*) says how to record who did what; this module gives
the defaults and decides author order. Patents, licensing and licence income are not covered here:
they are handled case by case.

---

## Three project types decide author order

**The PI is always first or last author, and always the corresponding author.**

| Project type | First author | The PI | Others |
|---|---|---|---|
| **PI-led**: the PI's idea, carried through by the PI (often with AI tools) | the PI | first | students who contributed, in order of contribution |
| **Student-led**: a PhD student's own line of work, or an MS/OPT student who earns it | that student | last | other contributors, in order of contribution |
| **Student team-led**: an MS/OPT team that carried the work | the students, in order of contribution | last | none |

Work can move from PI-led to student-led as a student makes it their own; that is why the type is
revisited before submission rather than fixed at kickoff.

## Default roles

**The defaults are a starting point: record the project type and any departure in `DECISIONS.md`.**
CRediT degrees are lead, equal or supporting (ANSI/NISO Z39.104).

| Contribution | PI | Students | Criteria |
|---|---|---|---|
| Conceptualization | Lead; equal or supporting only when the idea is the student's (rare) | Supporting; equal if they shaped the question | Who posed the research question and why it matters |
| Methodology | Lead; supporting once a student has grown the general strategy into their own method | Equal or supporting; lead when the method is theirs | Who designed the model or protocol the paper uses |
| Software | At least supporting (the PI checks and improves the code); lead when the PI directed AI-written code | Lead or equal when they wrote code the results depend on | Git history is the evidence, not a formula; AI-assisted commits count for whoever directed them |
| Validation | Equal by default; lead in PI-led work; supporting only when the PI reviewed a student's checks | Lead or equal | Who checked that the results replicate and are right |
| Formal analysis | Lead in PI-led work; supporting in student-led work | Lead in student-led work | Who did the analysis the paper reports |
| Investigation | Supporting; lead in PI-led work | Usually lead | Who ran the experiments, scenarios or fieldwork |
| Resources | Always lead: compute account, licences, lab, data access | Only if they brought a key dataset or tool | Who supplied what the work could not run without |
| Data curation | Supporting (judging sources); lead in PI-led work | Lead or equal when they assembled the data | Who built, cleaned and documented the data |
| Writing – original draft | Always: lead in PI-led work; supporting in student-led work, where the PI writes the abstract and the introduction's question, method framing and importance | Lead in student-led work; supporting otherwise | Who wrote the first version of each part |
| Writing – review & editing | Always lead | Required to be an author (supporting or more) | Every author reviews the manuscript before submission |
| Visualization | At least supporting (the PI checks and improves figures); lead when the PI directed AI-made figures | Lead or equal when they made the figures | Git history of the figure scripts is the evidence |
| Supervision | Always lead | Supporting only when mentoring other students | Who directed the work and the people |
| Project administration | Lead | Supporting when running a team or the timeline | Who kept the schedule, meetings and hand-offs |
| Funding acquisition | Lead when funded | Only if their own fellowship or grant funds it | Who won the money that paid for it |

## Author or acknowledgement

**A student is an author when they did a substantial part of the work, reviewed the manuscript, and agree to be named; otherwise they are acknowledged.**

A substantial part means lead or equal on at least one of Methodology, Software, Investigation,
Formal analysis, Data curation or Visualization. Agreement to be named follows *Naming students*
below. A student who leaves the lab keeps authorship if they met
the bar and review the final draft. The PI makes the final call on each paper, and where a journal's
own authorship criteria are stricter, the journal governs.

## Naming students

**A student is named only in the credit files, and only with their agreement: the README's
Contributions section, and `CITATION.cff` once the paper or report is published. Everywhere else a
student is referred to by role.**

This holds in every repository, private or public, because any of them may become public.

- "By role" means "the MS student", "the RA on the survey data" or "the student team", not a
  first name, initials or a username. It covers code, comments and docstrings, test data and
  fixtures, notebook outputs, docs, `DECISIONS.md`, `CLAUDE_LOG.md`, commit messages, branch
  names, and pull-request and issue text.
- Notebook metadata counts. Google Colab writes the editor's Google display name and account id
  into each cell's `executionInfo`; strip it before committing (e.g. `nbstripout`).
- Before publication `CITATION.cff` names no student; students are added when the paper or
  report is out and its author list is final.
- `pyproject.toml` `authors` (and any other package metadata) follows the `CITATION.cff` rule: no
  student before publication.
- A citation of published work names its authors as published, wherever it appears: a reference
  list, a docstring, a README. So does a link to a public repository that a published work came
  from, which may carry its author's account name. Citing a student's paper is credit, not a
  breach.
- `DECISIONS.md` records why a parameter or modelling choice was made, not who did what: a
  student who decided something appears there by role. The paper's or report's CRediT statement
  and the Contributions section are where roles are laid out.
- A student's own commits carry their own Git account as author. That is theirs to choose, not a
  breach of this rule; the message text still uses roles.
- A name found outside the credit files is removed from the current tree in its own commit. Names
  already in history stay until the repository is republished with fresh history (Part 0, *What
  goes on GitHub*).
- The PI and outside collaborators are named by surname wherever the work needs it.

Credit is the one place a name serves the student, and the place they would look to check it. A
name anywhere else is incidental and permanent: it survives in history, and a student can ask for
a Contributions line to change but cannot withdraw a name scattered through code and commits.

## AI tools

An AI tool holds no CRediT role and is not an author (Part 1). It is credited in two places: the
README's AI-tools line, naming the work it supported (usually Software, Visualization, Writing –
original draft, and finding sources) and who directed it; and, for a paper, the journal's own AI-use
declaration. Work an AI tool did under a person's direction counts as that person's contribution.
