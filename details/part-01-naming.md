# Part 1 module: naming

*A module of the standard. [`CLAUDE.md`](../CLAUDE.md) holds every rule that applies to every
session, states this module's condition, and quotes its boxed rules. This file holds the rules for
that condition, with their reasons.*

**Read when** a repository, folder or file series is named, or a person is named in prose or a
citation.

---

## Part 1 — The invariant core

### When the sort key and the readable label disagree, carry both

A name has two jobs: sort correctly for a machine, and read correctly for a person. Words rarely do
both. `Spring`, `Summer`, `Fall` sort alphabetically into `Fall, Spring, Summer` — which is not the
order they happen in, so every listing of a multi-term course is wrong and nothing says so.

**Number first for the machine, word second for the person:**

    2026_01_Spring_IE_5301_001
    2026_06_Summer_IE_5301_001
    2026_08_Fall_IE_5301_001

Use the **month the term starts**, not an ordinal 01/02/03. The month is real information: it
survives a term shifting, it matches how the registrar and Canvas already think, and it needs no
key to interpret. An ordinal is an index into a list somebody has to know.

Neither half is sufficient alone. `2026_01` does not read; `2026_Spring` does not sort.

**Research files take the number alone**, because there is no term and no name anyone uses:

    run045-rev01-leo          zero-padded sequence, where order is the point
    2026-09-03-slug           ISO date, where chronology is the point

Both sort natively and need no label. Adding a season to research output invents a discriminator
that does not exist.

**The general rule: use the discriminator that actually distinguishes, and make it sort.** For
course material that is the term. For runs it is the sequence. For records it is the date.

### Repository names lead with what the searcher already knows

    research     subject-method       sear-labs/lithium-optsc
    teaching     method-application   sear-labs/advopt-lithiumsc
    published    add journal + year   sear-labs/lithium-optsc-energies-2024
    websites     website-<name>       personal account
    grad school  gradschool-<name>    personal account

Lab-era research goes under the organization; personal work under the personal account.

**The first two are deliberately inverted, and the inversion is the rule — not the examples.** A
researcher searches by subject; a student searches by course. Each form leads with the half its
audience already has in mind, which is why `advopt-lithiumsc` reads backwards beside
`lithium-optsc` and is nonetheless correct: the student arriving has a course, not a commodity.

**Anyone who “fixes” the teaching form to match the research one has deleted the reason both
exist.** That is the failure this paragraph is here to prevent, and it is why the reason is written
down beside the forms rather than left to be inferred from a pair of examples.

**American spelling** — `optimization`, not `optimisation`. Lowercase, hyphen-separated, numbers
zero-padded. Not a style preference: see the cost below. A name freezes into every badge URL and
every install line in the repo, and those are not corrected by a rename. A rename redirects the
repo URL; it does not redirect anything already copied out of it. A name freezes into badge URLs,
install lines and the Zenodo record, and a rename after the first release breaks all three.

**Because the two forms invert, neither is findable by the other audience's search.** That is
the price of the inversion and it is paid in the organisation's repo list, where both forms
sit together. **Pay it with metadata, never with a rename** — a rename breaks every badge and
install line already copied out, and a topic breaks nothing:

    every repo carries topics naming BOTH halves    lithium, optimization, teaching
    and a one-line description leading with the other form's key term

A topic is editable forever; a name is not. This is the one place where the cheap fix and the
expensive fix are not the same shape.

### Refer to people by surname

**`Jones`, not `Erick`.** In anything another person reads — this standard, a README, a commit
message, a handoff — the surname is what identifies someone to a reader who does
not already know them, and it is what every citation format uses. A first name is internal
shorthand: it reads as familiarity to the people already in the room and as ambiguity to everyone
else, and a document written in shorthand does not survive being shared.

**In prose, surname alone — no suffix, no honorific, no first name.** `Jones`, not `Jones Jr.`,
not `Dr. Jones`, not `Erick`. Prose does not carry identity metadata.

**When surname alone does not identify one person, escalate — but only as far as it takes.** The
disambiguator differs by case, and reaching for the wrong one does not work:

1. **Surname alone.** `Conlin`. The default, and correct wherever only one person in the document
   carries that surname.
2. **Initial and surname** — two people sharing a surname but not a given name. `G. Conlin` and
   `J. Conlin`, never `Guillermo` and `John`. **If the initials collide too**, use the full given
   name — `John Conlin` and `Jane Conlin` — and only then.
3. **Surname and generational suffix** — two people sharing the surname *and* the given name, where
   an initial disambiguates nothing. `Jones Sr.` and `Jones Jr.` **Not** `E. C. Jones Jr.`: the
   suffix is doing the work, the initials are noise, and the combined form reads as a citation that
   has fallen into a sentence.
4. **The one name you have** — when only one is known. `Bryan`, if that is genuinely all the source
   carries. **Never invent the missing half:** a guessed surname is a misidentification that looks
   authoritative, which is worse than a name that is visibly partial. Say once that it is partial
   — *“Bryan (surname not recorded in the source documents)”* — so a bare first name among
   surnames reads as a limit of the record rather than as familiarity.

**Escalation is scoped to the document, not to the person.** A paper with one Conlin in it uses
`Conlin`; a roster listing both uses `G. Conlin` and `J. Conlin`. **The same person is written
differently in two documents, and that is correct** — the rule serves the reader in front of the
document, not a global registry.

**This governs prose only.** The citation rule below is unchanged.

**In a citation, the full form including the suffix**, because a citation *is* identity metadata and
a dropped suffix makes it the wrong person. Follow MLA: `Jones, Erick C., Jr.`

    CITATION.cff   family-names: Jones / given-names: Erick C. / name-suffix: Jr.
    BibTeX         author = {Jones, Jr., Erick C.}
    MLA            Jones, Erick C., Jr.

**BibTeX reads a three-part name as `Last, Jr, First`** — the suffix is the *middle* field. Written
in MLA order, `{Jones, Erick C., Jr.}`, it silently parses the given name as the suffix and the
suffix as the given name. This is the one place the two formats disagree, and it fails without an
error.

### Published work carries the journal and year

Research repos are named `subject-method` — `lithium-optsc`, `covid-optsc`. **When the work
accompanies a published paper, append the journal abbreviation and year:**

    lithium-optsc-energies-2024
    covid-optsc-ffutr-2021

The suffix does two jobs. It signals at a glance that the repo is a **frozen artifact behind a
publication** rather than active work, and it says **which** publication — which matters when one
project yields several papers.

**Never invent the abbreviation — look it up.** Two people inventing one for the same venue is the
failure this prevents, so every route below ends at an authority.

**1. The DOI stem, where the publisher encodes an alphabetic one.** Elsevier's `j.<code>` and
Frontiers' `f<code>` do:

    10.1016/j.scs.2020.102515     -> scs
    10.3389/ffutr.2021.652185     -> ffutr

**Springer, IEEE and Wiley encode a numeric journal id instead**, and the stem is unusable there:
`10.1007/s10669-021-09838-8` is Springer's journal **number** 10669, not an abbreviation. The rule's
original example happened to be a publisher where the stem works, which is why this gap stayed
invisible.

**2. Otherwise, Crossref's `short-container-title`, reduced to initials** — lowercased, dropping
articles and conjunctions:

    https://api.crossref.org/works/<doi>   ->  message.short-container-title

    "Environ Syst Decis"                  ->  esd
    "Sustainable Cities and Society"      ->  scs

**Reduce to initials rather than to the string itself, because Crossref returns whatever the
publisher deposited** — sometimes the ISO-4 abbreviation, sometimes the full title. The two examples
above are one of each. Initials give the same answer either way, and `scs` derived this way matches
Elsevier's own DOI stem, which is the check that the fallback agrees with rule 1.

**3. No DOI at all — use the venue's own acronym.** Conference proceedings are frequently not
DOI-registered, and a conference *is* known by its acronym, so the acronym is the authority rather
than something derived from it:

    IISE Annual Conference 2020   ->  der-decomp-iise-2020

**Then check that the result means something to a reader in the field.** Every route above can
return a fragment that tells a reader nothing. MDPI encodes an alphabetic DOI stem, so rule 1 gives
`en` for *Energies* and `su` for *Sustainability*. Keep the abbreviation only where a reader in the
field would recognise it (`scs`, `trd`, `esd`, `ffutr`). Where it is just a fragment of the
journal's name, spell the journal out instead (`energies`, `sustainability`, `logistics`). That is
the journal's own title, not an invented abbreviation, so the rule above still holds, and it is why
the example at the top reads `lithium-optsc-energies-2024` and not `lithium-optsc-en-2024`.

**This is a judgement call, so a session proposes the name and Jones confirms it** before the repo
is made public or released. Propose it with the route that produced it and the spelled-out
alternative. A name freezes (see *Repository names lead with what the searcher already knows*).
(`geothermal-siting-su-2025` followed rule 1 literally; it was
caught and renamed `geothermal-siting-sustainability-2025` before its first release, 2026-10-01.)

**The discriminator is *published*, not *has a DOI*.** A DOI test has a false negative: a
peer-reviewed conference paper at a venue that does not register DOIs fails it for a reason that has
nothing to do with its status, and would be filed as coursework beside a homework assignment. Where
a published work has no DOI, rule 3 above carries the suffix.

**The suffix is only for published work.** Unpublished research keeps plain `subject-method`. A repo
with no paper takes no journal — **inventing one would assert a publication that does not exist.**
`houston-covid-gis` carries no suffix because the map was never written up, even though it sits
under the same award as `covid-optsc-ffutr-2021`.

This **composes with** the table above rather than replacing it — the suffix is appended to a name
already formed by those rules, and a teaching repo behind a paper takes it too.

#### Cost of getting it wrong

What a name freezes: see *Repository names lead with what the searcher already knows*.

**Count both substitutions before renaming, and count them again immediately before running the
replace.** There are two, and only one looks like a placeholder — `USERNAME` announces itself, while
the hardcoded repo name sits beside it reading like a real name. Measured in one repo on 2026-09-03:
62 and 64 occurrences across git-tracked files, against 78 and 80 including compiled bytecode, which
regenerates and must not be edited. **A replace run against the wrong figure leaves survivors, and
every survivor is a badge pointing at a repo that does not exist** — which presents as a hosting
fault, so the search starts in the wrong place.
