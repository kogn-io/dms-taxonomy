# dms-taxonomy

## Projekt

Modulare SKOS-Taxonomie für die Dokumentenablage von Privathaushalten und Selbstständigen in
Deutschland, mit einem generierten Viewer auf GitHub Pages. Unabhängig von einem bestimmten
Dokumentenmanagementsystem. Entscheidungen mit Begründung: `docs/decisions.md`; offene Fragen
und geplante Arbeit sind GitHub-Issues, nicht Markdown-Listen.

## Struktur

- `vocab/*.ttl`: die Vokabulare, Turtle, maßgebliche Quelle. Eine Datei je `skos:ConceptScheme`.
  Dateiname = Slug des Schemas (`vocab/<schema>.ttl`), weil die w3id-Weiterleitung Turtle
  allgemein dorthin führt; einzige Ausnahme ist `facet-doctype.ttl` für `rec:doctype`.
- `tools/build.py`: prüft die Vokabulare und erzeugt `_site/` (Viewer, `data.json`, eine Seite je
  Konzept unter seinem IRI-Pfad, Kopie der Turtle-Dateien).
- `site/`: statischer Viewer (HTML, CSS, JavaScript ohne Abhängigkeiten).
- `.github/workflows/pages.yml`: prüft jeden Push und Pull Request, veröffentlicht `main` per
  GitHub Actions auf Pages (kein `gh-pages`-Branch).

## Modellierungsregeln

- **Facetten statt eines Baums.** Ein Modulbaum gliedert nur nach Lebensbereich bzw. Funktion.
  Dokumenttyp, Gegenpartei, Steuerbezug und Status sind eigene Facetten, keine Äste.
- **Module:** Privathaushalt (für jeden nutzbar), Geschäft-Kern (jede Geschäftstätigkeit),
  Erweiterungen je Rechtsform, gemeinsame Facetten. Kein Modul setzt eine Selbstständigkeit voraus,
  der Privathaushalt keine Ehe.
- **Akteure** (Personen, Haushalte, Unternehmen) sind keine Konzepte der Taxonomie.
- **Ablageort:** Der Bereich folgt aus der Art des Dings, nie aus Eigentum oder Verwendung (E24).
  Jede Art von Ding trägt als eigene Eigenschaften, ob sie einen eigenen Ordner bildet, in welchem
  Bereich er liegt und welches Merkmal ihn benennt (E23).
- **Aufbewahrung** reicht bis zum Ende der Frist des Dokumenttyps oder der Pflichten und Ansprüche,
  an denen das Dokument hängt, je nachdem, was später kommt; nie am Bereich (E6). Jede Frist nennt
  Dauer und Startereignis (E25).
- Jedes Konzept: genau ein `skos:prefLabel` je `@de` und `@en`, `skos:definition` in beiden
  Sprachen, `skos:scopeNote` mit Beispielen und Abgrenzung, genau ein `skos:inScheme`. Eine
  inhaltliche Änderung ist erst vollständig, wenn beide Sprachen sie tragen.
- Jedes Schema trägt `dcterms:license <https://creativecommons.org/licenses/by/4.0/>`.
- Top-Konzepte tragen `skos:topConceptOf` und stehen in `skos:hasTopConcept` des Schemas.
- Deutsche Texte mit echten Umlauten und ß, nicht ae/oe/ue/ss.

## IRIs

- Basis `https://w3id.org/kognio/records/` (Präfix `rec:`); Schema `rec:<modul>`, Konzepte
  `rec:<modul>/<slug>`. Die Ontologie liegt unter `https://w3id.org/kognio/records/ontology#` (E7).
- Slugs englisch, klein, mit Bindestrich (`work-income`). Notationen (`P01`) sind
  Sortierschlüssel, keine Identität.
- Bis Version 1.0 (Feldversuch) dürfen Konzepte umbenannt, verschoben und gelöscht werden.
  Ab 1.0 wird ein Konzept nicht mehr umbenannt oder gelöscht, sondern mit `owl:deprecated`
  und `dcterms:isReplacedBy` stillgelegt.

## Bauen

```sh
pip install rdflib
python3 tools/build.py --check-only   # nur prüfen
python3 tools/build.py                # prüfen und _site/ erzeugen
```

Neue Prüfregeln gehören in `validate()` in `tools/build.py`, damit sie auch im Workflow greifen.
