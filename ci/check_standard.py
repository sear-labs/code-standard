#!/usr/bin/env python3
"""Check the standard's structure: the core CLAUDE.md, its details/ modules, and templates/.

Standard library only. Run from anywhere:

    python ci/check_standard.py            # checks the repository this file sits in
    python ci/check_standard.py --root DIR # checks another copy

Each check prints what it read and how many items it compared, then PASS or FAIL. The exit
code is 1 if any check fails. The checks (CLAUDE.md, Part 0):

  a  size        the core is at most CAP words, and states that cap
  b  links       every relative link and every details/ path named resolves, and every #anchor is
                 a heading slug as GitHub makes it
  c  coverage    every module has a router entry, and its "Read when" line matches the router's
  d  quotes      every "> RULE:" quote is a whitespace-normalised substring of its module
  e  rule text   in details/, a sentence using never/must/always/do not sits in a section that
                 the core quotes from, or in a section ci/rule-allowlist.txt names with a reason
  f  router      a "Read when" condition holds no command and no never/always/must
  g  templates   templates/ cites only Parts, rules and headings that exist, and quotes verbatim
  h  xrefs       every "Part N" and "Part N, *Heading*" / "see *Heading*" resolves
"""
import argparse
import os
import re
import sys

CAP = 6750  # the core states the same number; check (a) compares the two

RULE_WORDS = re.compile(r"\b(never|must|always|do not)\b", re.IGNORECASE)
COMMANDS = {"git", "gh", "pip", "python", "python3", "make", "pytest", "npm", "conda", "cd",
            "rm", "mv", "cp", "curl", "ruff", "bash", "sh", "uv", "jupyter", "quarto"}
PARTS_RESERVED = {"11"}  # Part 11 belongs to each project's own file


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def norm(s):
    return " ".join(s.split())


def slugify(text):
    """GitHub's heading slug: rendered text, lowercased, punctuation dropped, spaces to hyphens."""
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    t = re.sub(r"[`*]", "", t).strip().lower()
    t = re.sub(r"[^\w\- ]", "", t)
    return t.replace(" ", "-")


def strip_md(text):
    """Heading text as a reader sees it: no backticks, no emphasis markers."""
    return re.sub(r"[`*]", "", text).strip()


def headings(text):
    """[(level, text, slug, line_no)] with GitHub's duplicate suffixes; skips fenced code."""
    out, seen, fence = [], {}, False
    for i, line in enumerate(text.split("\n"), 1):
        if line.lstrip().startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        m = re.match(r"^(#{1,6}) +(.+?) *#*$", line)
        if m:
            base = slugify(m.group(2))
            n = seen.get(base, 0)
            seen[base] = n + 1
            out.append((len(m.group(1)), m.group(2), base if n == 0 else f"{base}-{n}", i))
    return out


def blocks(text):
    """Blank-line-separated blocks as (first_line_no, [lines]); a fenced block is one block."""
    lines, out, cur, start, fence = text.split("\n"), [], [], None, False
    for i, line in enumerate(lines, 1):
        if line.lstrip().startswith("```"):
            if not cur:
                start = i
            cur.append(line)
            fence = not fence
            continue
        if not fence and not line.strip():
            if cur:
                out.append((start, cur))
            cur = []
            continue
        if not cur:
            start = i
        cur.append(line)
    if cur:
        out.append((start, cur))
    return out


class Std:
    def __init__(self, root):
        self.root = root
        self.core_path = os.path.join(root, "CLAUDE.md")
        self.core = read(self.core_path)
        ddir = os.path.join(root, "details")
        self.modules = {}
        if os.path.isdir(ddir):
            for n in sorted(os.listdir(ddir)):
                if n.endswith(".md"):
                    self.modules["details/" + n] = read(os.path.join(ddir, n))
        self.routers, self.quotes, self.router_errors = self._parse_router()

    def files(self):
        yield "CLAUDE.md", self.core
        yield from self.modules.items()

    def _parse_router(self):
        routers, quotes, errors = [], [], []
        current = None
        for start, blk in blocks(self.core):
            first = blk[0]
            m = re.match(r"^\*\*Read when\*\* (.+): \[`(details/[^`]+)`\]\(([^)]+)\)\.$", norm(" ".join(blk)))
            if m:
                if m.group(2) != m.group(3):
                    errors.append(f"CLAUDE.md:{start}: router link text {m.group(2)} and target {m.group(3)} differ")
                current = {"line": start, "cond": m.group(1), "module": m.group(2)}
                routers.append(current)
                continue
            if first.startswith("> RULE:"):
                body = norm(" ".join(re.sub(r"^>\s?", "", l) for l in blk))
                body = body[len("RULE:"):].strip()
                if current is None:
                    errors.append(f"CLAUDE.md:{start}: RULE quote before any router entry")
                    continue
                quotes.append({"line": start, "text": body, "module": current["module"]})
            elif re.match(r"^#{1,2} ", first):
                current = None  # a new Part ends the previous router entry
        return routers, quotes, errors

    def module_cond(self, name):
        for start, blk in blocks(self.modules[name]):
            m = re.match(r"^\*\*Read when\*\* (.+)\.$", norm(" ".join(blk)))
            if m:
                return m.group(1), start
        return None, None

    def part_of_headings(self):
        """{part_id: set(heading texts)} across core and modules, by nearest '## Part X' above."""
        parts = {}
        for name, text in self.files():
            part = None
            for lvl, h, _s, _l in headings(text):
                m = re.match(r"Part (\d+[a-z]?) ", h)
                if lvl == 2 and m:
                    part = m.group(1)
                    parts.setdefault(part, set())
                elif part is not None:
                    parts[part].add(strip_md(h))
        return parts

    def part_of_bold(self):
        """{part_id: set(bold spans)}: a reference may name a boxed rule's bold lead, not only a heading."""
        parts = {}
        for _name, text in self.files():
            chunks = re.split(r"(?m)^## Part (\d+[a-z]?) .*$", text)
            for k in range(1, len(chunks), 2):
                for b in re.findall(r"\*\*(.+?)\*\*", re.sub(r"(?m)^\s*>\s?", "", chunks[k + 1]), re.DOTALL):
                    parts.setdefault(chunks[k], set()).add(norm(strip_md(b)))
        return parts

    def all_headings(self):
        return {strip_md(h) for _n, t in self.files() for _l, h, _s, _i in headings(t)}


def mod_plain(text):
    """Module text with blockquote markers removed and whitespace collapsed, for (d)."""
    return norm("\n".join(re.sub(r"^\s*>\s?", "", l) for l in text.split("\n")))


# --------------------------------------------------------------------------- checks

def check_a(s, out):
    n = len(s.core.split())
    stated = re.search(r"This file stays under ([\d,]+) words", s.core)
    out.append(f"  core CLAUDE.md: {n:,} words; cap {CAP:,}; the core states "
               f"{stated.group(1) if stated else 'no cap'}")
    for name, text in s.modules.items():
        out.append(f"    {name}: {len(text.split()):,} words")
    errs = []
    if n > CAP:
        errs.append(f"CLAUDE.md has {n:,} words, over the cap of {CAP:,}. A later addition to the "
                    f"core removes as much as it adds.")
    if not stated or int(stated.group(1).replace(",", "")) != CAP:
        errs.append(f"CLAUDE.md's stated cap ({stated.group(1) if stated else 'missing'}) differs "
                    f"from CAP in ci/check_standard.py ({CAP:,}); change both or neither.")
    return errs


def check_b(s, out):
    errs, n_links, n_anchor = [], 0, 0
    slugs_cache = {}

    def slugs(path):
        if path not in slugs_cache:
            slugs_cache[path] = {h[2] for h in headings(read(path))}
        return slugs_cache[path]

    targets = list(s.files())
    for name, text in targets:
        base = os.path.dirname(os.path.join(s.root, name))
        fence = False
        for i, line in enumerate(text.split("\n"), 1):
            if line.lstrip().startswith("```"):
                fence = not fence
            if fence:
                continue
            for m in re.finditer(r"\]\(([^)\s]+)\)", line):
                t = m.group(1)
                if re.match(r"^[a-z]+:", t) or t.startswith("<"):
                    continue
                # a placeholder such as ../... is an example, not a link; Windows resolves
                # "..." to the current folder, so without this the check passes there and fails on Linux
                if "..." in t:
                    continue
                n_links += 1
                path, _, anchor = t.partition("#")
                full = os.path.normpath(os.path.join(base, path)) if path else os.path.join(s.root, name)
                if not os.path.exists(full):
                    errs.append(f"{name}:{i}: link target does not exist: {t}")
                    continue
                if anchor:
                    n_anchor += 1
                    if full.endswith(".md") and anchor not in slugs(full):
                        errs.append(f"{name}:{i}: anchor #{anchor} is not a heading in {path or name}")
            # a module path named in prose must exist too
            for m in re.finditer(r"(?<![\w/.])(details/[\w.-]+\.md)", line):
                if not os.path.exists(os.path.join(s.root, m.group(1))):
                    errs.append(f"{name}:{i}: no such module: {m.group(1)}")
    out.append(f"  {n_links} relative links read, {n_anchor} with an anchor, across {len(targets)} files")
    return errs


def check_c(s, out):
    errs = list(s.router_errors)
    by_mod = {}
    for r in s.routers:
        by_mod.setdefault(r["module"], []).append(r)
        if r["module"] not in s.modules:
            errs.append(f"CLAUDE.md:{r['line']}: router entry names {r['module']}, which does not exist")
    for name in s.modules:
        if name not in by_mod:
            errs.append(f"{name}: no router entry in CLAUDE.md")
            continue
        cond, line = s.module_cond(name)
        if cond is None:
            errs.append(f"{name}: no '**Read when** ...' line")
            continue
        for r in by_mod[name]:
            if norm(r["cond"]) != norm(cond):
                errs.append(f"{name}:{line}: Read when differs from CLAUDE.md:{r['line']}\n"
                            f"      module: {cond}\n      router: {r['cond']}")
    out.append(f"  {len(s.routers)} router entries; {len(s.modules)} modules")
    return errs


def check_d(s, out):
    errs = []
    plain = {n: mod_plain(t) for n, t in s.modules.items()}
    for q in s.quotes:
        mod = plain.get(q["module"])
        if mod is None or q["text"] not in mod:
            errs.append(f"CLAUDE.md:{q['line']}: RULE quote is not verbatim in {q['module']}: "
                        f"{q['text'][:90]}")
    out.append(f"  {len(s.quotes)} RULE quotes compared with their modules")
    return errs


def sections(text):
    """[(slug, heading, first_line, [lines])] split at every heading; preamble has slug ''."""
    hs = headings(text)
    lines = text.split("\n")
    marks = [(0, "", "")] + [(h[3], h[2], h[1]) for h in hs]
    out = []
    for k, (ln, slug, h) in enumerate(marks):
        end = marks[k + 1][0] - 1 if k + 1 < len(marks) else len(lines)
        out.append((slug, h, ln, lines[ln:end] if ln else lines[:end]))
    return out


def prose_sentences(lines, first_line):
    """Sentences outside code, blockquotes and headings, with their line numbers."""
    text = "\n".join(lines)
    res = []
    for start, blk in blocks(text):
        if blk[0].lstrip().startswith("```") or blk[0].startswith("    "):
            continue
        keep = [l for l in blk if not l.lstrip().startswith(">") and not re.match(r"^#{1,6} ", l)]
        para = norm(re.sub(r"`[^`]*`", "", " ".join(keep)))
        for sent in re.split(r"(?<=[.!?])\s+", para):
            if sent:
                res.append((first_line + start, sent))
    return res


def load_allowlist(s):
    path = os.path.join(s.root, "ci", "rule-allowlist.txt")
    entries, errs = {}, []
    if not os.path.exists(path):
        return entries, errs
    for i, line in enumerate(read(path).split("\n"), 1):
        if not line.strip() or line.startswith("#"):
            continue
        key, sep, reason = line.partition(" | ")
        if not sep or not reason.strip():
            errs.append(f"ci/rule-allowlist.txt:{i}: an entry needs ' | <reason>': {line}")
            continue
        entries[key.strip()] = (i, reason.strip())
    return entries, errs


def check_e(s, out):
    allow, errs = load_allowlist(s)
    used, n_sent, n_sect = set(), 0, 0
    quotes_by_mod = {}
    for q in s.quotes:
        quotes_by_mod.setdefault(q["module"], []).append(q["text"])
    for name, text in s.modules.items():
        qs = quotes_by_mod.get(name, [])
        for slug, h, ln, lines in sections(text):
            sents = [(l, x) for l, x in prose_sentences(lines, ln) if RULE_WORDS.search(x)]
            if not sents:
                continue
            n_sect += 1
            n_sent += len(sents)
            sect_plain = mod_plain("\n".join(lines))
            if any(q in sect_plain for q in qs):
                continue
            key = f"{name}#{slug}"
            if key in allow:
                used.add(key)
                continue
            l, x = sents[0]
            errs.append(f"{name}:{l}: rule language in section '{h or '(preamble)'}', which the core "
                        f"does not quote and ci/rule-allowlist.txt does not name ({len(sents)} "
                        f"sentence(s)), e.g.: {x[:100]}")
    for key, (i, _r) in allow.items():
        if key not in used:
            errs.append(f"ci/rule-allowlist.txt:{i}: {key} names no section that needs it "
                        f"(gone, renamed, or now quoted)")
    out.append(f"  {n_sent} rule-language sentences in {n_sect} module sections; "
               f"{len(allow)} allowlisted sections")
    return errs


def check_f(s, out):
    errs = []
    for r in s.routers:
        cond = r["cond"]
        for m in re.finditer(r"`([^`]+)`", cond):
            span = m.group(1)
            if re.search(r"\s", span) or span.split()[0] in COMMANDS:
                errs.append(f"CLAUDE.md:{r['line']}: Read when holds a command, `{span}`; "
                            f"a condition says when, not what to do")
        if re.search(r"\b(never|always|must)\b", cond, re.IGNORECASE):
            errs.append(f"CLAUDE.md:{r['line']}: Read when holds never/always/must: {cond}")
    out.append(f"  {len(s.routers)} Read when conditions read")
    return errs


def part_ids(s):
    return {m.group(1) for _l, h, _s, _i in headings(s.core)
            for m in [re.match(r"Part (\d+[a-z]?) ", h)] if m} | PARTS_RESERVED


def refs_by_part(s):
    """What 'Part N, *X*' may name: a heading in Part N, or the bold lead of a rule in it."""
    out = {}
    for src in (s.part_of_headings(), s.part_of_bold()):
        for k, v in src.items():
            out.setdefault(k, set()).update(v)
    return out


def heading_matches(ref, pool):
    r = strip_md(ref).rstrip(".,;:").lower()
    return any(h.lower() == r or h.lower().startswith(r) for h in pool) if len(r) >= 8 else True


XREF_PATTERNS = [
    re.compile(r"\bParts? (\d+[a-z]?), \*([^*]+)\*"),
    re.compile(r"\b[Ss]ee \*([^*]+)\*"),
    re.compile(r"\*([^*]+)\* \(Part (\d+[a-z]?)\)"),
]


def xref_errors(name, text, s, parts, by_part, every):
    errs, n = [], 0
    fence = False
    for i, line in enumerate(text.split("\n"), 1):
        if line.lstrip().startswith("```"):
            fence = not fence
        if fence:
            continue
        for m in re.finditer(r"\bPart (\d+[a-z]?)\b", line):
            n += 1
            if m.group(1) not in parts:
                errs.append(f"{name}:{i}: Part {m.group(1)} does not exist")
        for m in re.finditer(r"\bParts (\d+[a-z]?)[–-](\d+[a-z]?)\b", line):
            for p in m.groups():
                n += 1
                if p not in parts:
                    errs.append(f"{name}:{i}: Part {p} does not exist")
        for k, pat in enumerate(XREF_PATTERNS):
            for m in pat.finditer(line):
                n += 1
                if k == 0:
                    part, ref = m.group(1), m.group(2)
                elif k == 1:
                    part, ref = None, m.group(1)
                else:
                    ref, part = m.group(1), m.group(2)
                pool = by_part.get(part, set()) if part else every
                if not heading_matches(ref, pool):
                    where = f"Part {part}" if part else "the standard"
                    errs.append(f"{name}:{i}: *{ref}* is not a heading in {where}")
    return errs, n


def check_h(s, out):
    parts, by_part, every = part_ids(s), refs_by_part(s), s.all_headings()
    errs, total = [], 0
    for name, text in s.files():
        e, n = xref_errors(name, text, s, parts, by_part, every)
        errs += e
        total += n
    out.append(f"  {total} Part and heading references read in CLAUDE.md and details/")
    return errs


def check_g(s, out):
    parts, by_part, every = part_ids(s), refs_by_part(s), s.all_headings()
    rules = set()
    in_p1 = False
    for line in s.core.split("\n"):
        if line.startswith("## "):
            in_p1 = line.startswith("## Part 1 ")
        m = re.match(r"^(\d+)\. ", line)
        if in_p1 and m:
            rules.add(m.group(1))
    standard = mod_plain(s.core) + " " + " ".join(mod_plain(t) for t in s.modules.values())
    errs, n, nfiles = [], 0, 0
    tdir = os.path.join(s.root, "templates")
    for dp, _dn, fns in os.walk(tdir):
        for fn in sorted(fns):
            path = os.path.join(dp, fn)
            rel = os.path.relpath(path, s.root).replace(os.sep, "/")
            try:
                text = read(path)
            except UnicodeDecodeError:
                continue
            nfiles += 1
            e, k = xref_errors(rel, text, s, parts, by_part, every)
            errs += e
            n += k
            for i, line in enumerate(text.split("\n"), 1):
                for m in re.finditer(r"\bPart 1,? rule (\d+)", line):
                    n += 1
                    if m.group(1) not in rules:
                        errs.append(f"{rel}:{i}: Part 1 has no rule {m.group(1)}")
            for start, blk in blocks(text):
                if blk[0].startswith("> RULE:"):
                    n += 1
                    q = norm(" ".join(re.sub(r"^>\s?", "", l) for l in blk))[len("RULE:"):].strip()
                    if q not in standard:
                        errs.append(f"{rel}:{start}: RULE quote no longer matches the standard: {q[:90]}")
    out.append(f"  {nfiles} template files read; {n} references and quotes checked")
    return errs


CHECKS = [("a", "size", check_a), ("b", "links and anchors", check_b), ("c", "coverage", check_c),
          ("d", "RULE quotes", check_d), ("e", "rule language in modules", check_e),
          ("f", "router conditions", check_f), ("g", "templates", check_g),
          ("h", "cross-references", check_h)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    ap.add_argument("--only", default="", help="letters of the checks to run, e.g. 'bd'")
    args = ap.parse_args()
    s = Std(args.root)
    failed = []
    for letter, title, fn in CHECKS:
        if args.only and letter not in args.only:
            continue
        out = []
        errs = fn(s, out)
        print(f"({letter}) {title}: {'FAIL' if errs else 'PASS'}")
        for line in out:
            print(line)
        for e in errs:
            print(f"  FAIL {e}")
        if errs:
            failed.append(letter)
    if not s.modules:
        print("FAIL no details/ modules found; nothing was checked against them")
        failed.append("-")
    print("result:", "FAIL " + ",".join(failed) if failed else "PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
