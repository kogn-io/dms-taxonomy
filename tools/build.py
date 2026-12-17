#!/usr/bin/env python3
"""Validate the SKOS vocabularies in vocab/ and build the static site in _site/.

Usage: python3 tools/build.py [--check-only]

Checks (build fails on any error):
  - every file parses as Turtle
  - every skos:Concept is in exactly one scheme
  - exactly one skos:prefLabel per language, for each of LANGS
  - skos:broader / skos:narrower / skos:related point to known concepts
  - top concepts have no broader concept; concepts without broader are top concepts
  - no cycles in the broader hierarchy
  - notations are unique within a scheme
  - every scheme states dcterms:license
"""
import html
import json
import shutil
import sys
from pathlib import Path

from rdflib import Graph, Literal
from rdflib.namespace import DCTERMS, RDF, SKOS

ROOT = Path(__file__).resolve().parent.parent
VOCAB = ROOT / "vocab"
SITE_SRC = ROOT / "site"
OUT = ROOT / "_site"
BASE = "https://w3id.org/kognio/records/"
LANGS = ("de", "en")


def labels(g, s, p):
    out = {}
    for o in g.objects(s, p):
        if isinstance(o, Literal):
            out.setdefault(o.language or "", []).append(str(o))
    return out


def first(d):
    return {k: v[0] for k, v in d.items()}


def local(iri):
    return iri[len(BASE):] if iri.startswith(BASE) else iri


def load():
    g = Graph()
    files = sorted(VOCAB.glob("*.ttl"))
    errors = []
    scheme_files = {}
    for f in files:
        try:
            part = Graph().parse(f, format="turtle")
        except Exception as e:  # noqa: BLE001
            errors.append(f"{f.name}: parse error: {e}")
            continue
        for s in part.subjects(RDF.type, SKOS.ConceptScheme):
            scheme_files[str(s)] = f.name
        g += part
    return g, scheme_files, errors


def validate(g):
    errors = []
    concepts = set(g.subjects(RDF.type, SKOS.Concept))
    schemes = set(g.subjects(RDF.type, SKOS.ConceptScheme))
    for s in sorted(schemes):
        pl = labels(g, s, SKOS.prefLabel)
        for lang in LANGS:
            if len(pl.get(lang, [])) != 1:
                errors.append(f"{local(s)}: scheme needs exactly one prefLabel@{lang}")
        if (s, DCTERMS.license, None) not in g:
            errors.append(f"{local(s)}: scheme needs dcterms:license")
    for c in sorted(concepts):
        name = local(str(c))
        sch = set(g.objects(c, SKOS.inScheme))
        if len(sch) != 1 or not sch <= schemes:
            errors.append(f"{name}: must be in exactly one known scheme, has {len(sch)}")
        pl = labels(g, c, SKOS.prefLabel)
        for lang in LANGS:
            if len(pl.get(lang, [])) != 1:
                errors.append(f"{name}: needs exactly one prefLabel@{lang}")
        for p in (SKOS.broader, SKOS.narrower, SKOS.related):
            for o in g.objects(c, p):
                if o not in concepts:
                    errors.append(f"{name}: {p.split('#')[-1]} points to unknown {o}")
        top = set(g.objects(c, SKOS.topConceptOf)) | {
            s for s in g.subjects(SKOS.hasTopConcept, c)
        }
        broader = set(g.objects(c, SKOS.broader)) | set(g.subjects(SKOS.narrower, c))
        if top and broader:
            errors.append(f"{name}: top concept must not have a broader concept")
        if not top and not broader:
            errors.append(f"{name}: neither top concept nor has a broader concept")
        for t in top:
            if (t, SKOS.hasTopConcept, c) not in g or (c, SKOS.topConceptOf, t) not in g:
                errors.append(f"{name}: hasTopConcept and topConceptOf must both be stated")
    # cycles
    parents = {c: set(g.objects(c, SKOS.broader)) | set(g.subjects(SKOS.narrower, c)) for c in concepts}
    for c in concepts:
        seen, stack = set(), list(parents[c])
        while stack:
            p = stack.pop()
            if p == c:
                errors.append(f"{local(str(c))}: cycle in broader hierarchy")
                break
            if p not in seen:
                seen.add(p)
                stack.extend(parents.get(p, ()))
    # notations
    seen = {}
    for c in concepts:
        for n in g.objects(c, SKOS.notation):
            key = (next(iter(g.objects(c, SKOS.inScheme)), None), str(n))
            if key in seen:
                errors.append(f"{local(str(c))}: notation {n} also used by {local(str(seen[key]))}")
            seen[key] = c
    return errors


def to_data(g, scheme_files):
    concepts = {}
    for c in g.subjects(RDF.type, SKOS.Concept):
        broader = set(g.objects(c, SKOS.broader)) | set(g.subjects(SKOS.narrower, c))
        narrower = set(g.objects(c, SKOS.narrower)) | set(g.subjects(SKOS.broader, c))
        related = set(g.objects(c, SKOS.related)) | set(g.subjects(SKOS.related, c))
        concepts[str(c)] = {
            "scheme": str(next(iter(g.objects(c, SKOS.inScheme)))),
            "notation": next((str(n) for n in g.objects(c, SKOS.notation)), None),
            "pref": first(labels(g, c, SKOS.prefLabel)),
            "alt": labels(g, c, SKOS.altLabel),
            "definition": first(labels(g, c, SKOS.definition)),
            "scope": first(labels(g, c, SKOS.scopeNote)),
            "broader": sorted(map(str, broader)),
            "narrower": sorted(map(str, narrower)),
            "related": sorted(map(str, related)),
            "mappings": {
                p.split("#")[-1]: sorted(map(str, g.objects(c, p)))
                for p in (SKOS.exactMatch, SKOS.closeMatch, SKOS.broadMatch, SKOS.narrowMatch, SKOS.relatedMatch)
                if any(True for _ in g.objects(c, p))
            },
        }
    order = lambda iri: (concepts[iri]["notation"] or "~", concepts[iri]["pref"].get("de", iri))  # noqa: E731
    for c in concepts.values():
        c["narrower"].sort(key=order)
    schemes = []
    for s in g.subjects(RDF.type, SKOS.ConceptScheme):
        schemes.append({
            "iri": str(s),
            "pref": first(labels(g, s, SKOS.prefLabel)),
            "definition": first(labels(g, s, SKOS.definition)),
            "top": sorted((str(t) for t in g.objects(s, SKOS.hasTopConcept)), key=order),
            "file": scheme_files.get(str(s)),
        })
    schemes.sort(key=lambda s: (s["iri"] != BASE + "private", s["iri"]))
    return {"base": BASE, "langs": list(LANGS), "schemes": schemes, "concepts": concepts}


CONCEPT_PAGE = """<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{root}style.css">
<link rel="alternate" type="text/turtle" href="{root}vocab/{file}">
</head><body class="concept-page"><main>
<p class="iri">{iri}</p>
<h1>{title_de} <span class="en">/ {title_en}</span></h1>
<p>{def_de}</p><p class="en">{def_en}</p>
<p><a href="{root}#{iri}">Im Viewer öffnen / open in viewer</a></p>
</main></body></html>
"""


def build(g, scheme_files):
    data = to_data(g, scheme_files)
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(SITE_SRC, OUT)
    (OUT / "vocab").mkdir()
    for f in sorted(VOCAB.glob("*.ttl")):
        shutil.copy(f, OUT / "vocab" / f.name)
    (OUT / "data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    by_scheme_file = {s["iri"]: s["file"] for s in data["schemes"]}
    # One page per concept at its IRI path, as target for w3id redirects.
    for iri, c in data["concepts"].items():
        if not iri.startswith(BASE):
            continue
        rel = iri[len(BASE):]
        target = OUT / rel / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        root = "../" * (rel.count("/") + 1)
        e = html.escape
        target.write_text(CONCEPT_PAGE.format(
            title=e(c["pref"].get("de", rel)), title_de=e(c["pref"].get("de", "")),
            title_en=e(c["pref"].get("en", "")), def_de=e(c["definition"].get("de", "")),
            def_en=e(c["definition"].get("en", "")), iri=e(iri), root=root,
            file=e(by_scheme_file.get(c["scheme"]) or ""),
        ), encoding="utf-8")
    return data


def main():
    g, scheme_files, errors = load()
    if not errors:
        errors = validate(g)
    if errors:
        print("Validation failed:", file=sys.stderr)
        for e in errors:
            print("  - " + e, file=sys.stderr)
        sys.exit(1)
    n_c = len(set(g.subjects(RDF.type, SKOS.Concept)))
    n_s = len(set(g.subjects(RDF.type, SKOS.ConceptScheme)))
    print(f"OK: {n_s} schemes, {n_c} concepts")
    if "--check-only" not in sys.argv:
        build(g, scheme_files)
        print(f"Site written to {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
