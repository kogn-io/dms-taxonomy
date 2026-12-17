# DMS-Taxonomie

Modulare SKOS-Taxonomie für die Dokumentenablage von Privathaushalten und Selbstständigen in
Deutschland. Die Taxonomie ist zweisprachig (Deutsch, Englisch) und unabhängig von einem
bestimmten Dokumentenmanagementsystem.

**Viewer:** https://kogn-io.github.io/dms-taxonomy/
**Basis-IRI:** `https://w3id.org/kognio/dms/` (Weiterleitung bei w3id noch nicht beantragt)

> Status: Entwurf. IRIs, Notationen und Struktur können sich noch ändern.

## Aufbau

Die Ablage wird nicht in einem einzigen Baum gegliedert, sondern über **Facetten**. Der Baum
ordnet nur nach Lebensbereich bzw. Funktion; alles andere ist eine eigene Achse.

| Facette | Frage | Datei |
|---|---|---|
| Bereich / Funktion | Worum geht es? | `vocab/private.ttl` (später weitere Module) |
| Dokumenttyp | Was für ein Dokument ist es? | `vocab/facet-doctype.ttl` |
| Gegenpartei | Von wem / an wen? | Instanzdaten, keine Taxonomie |
| Steuerbezug | Für welche Anlage bzw. welches Konto relevant? | geplant |
| Verwendung | Privat, betrieblich, Vermietung, mit Anteil? | geplant (E13, E19) |
| Status / Frist | Aktiv, abgeschlossen, aufbewahren bis? | geplant |

Wem ein Dokument gehört (Person, Haushalt, Unternehmen), ist keine Kategorie der Taxonomie. Im
Ablagebaum steht der Rechtsträger aber ganz oben (E14): Privatperson, Freiberufler und
Einzelunternehmer teilen den Stamm Haushalt, jede Gesellschaft hat einen eigenen. Privat oder
geschäftlich ist kein Ordner, sondern die Facette Verwendung.

## Module

| Modul | Inhalt | Stand |
|---|---|---|
| Privathaushalt | Lebensbereiche, nutzbar für jeden Haushalt | Top-Ebene im Entwurf |
| Geschäft-Kern | Funktionen jeder Geschäftstätigkeit | geplant |
| Erweiterung Einzeltätigkeit | Freiberufler und Einzelunternehmer (EÜR, §19 UStG, KSK) | geplant |
| Erweiterung Gesellschaft | GmbH, Personengesellschaften | mitgedacht, später |
| Gemeinsame Facetten | Dokumenttyp, Aufbewahrungsfrist, Steuerbezug | Dokumenttyp im Entwurf |

Die Module sagen, welche Arten für wen relevant sind, nicht, wo ein Ordner liegt.

## Zielmodell (Entwurf)

Über der Ablage entsteht eine zweite Schicht: die Dinge im Leben (Gegenstände, Verhältnisse,
Pflichten und Ansprüche, Gestaltungsfristen, Vorgänge), an denen Dokumente als Belege hängen.
Aus dem Ding folgt der Ablageort: Rechtsträger › Bereich › Ding › Verhältnis › Zeit, zum
Beispiel Haushalt › Mobilität › Auto › Kfz-Versicherung. Die Taxonomie liefert dafür nur die
Arten; die Dinge selbst legt ein Ablagesystem an.

- Skizze: [`docs/entwurf/skizze.html`](docs/entwurf/skizze.html)
- Test an drei erfundenen Beispielfiguren: [`docs/entwurf/simulation.html`](docs/entwurf/simulation.html)
- Beide Seiten erzeugt `docs/entwurf/build.sh` (benötigt Graphviz).

Noch nicht als Turtle umgesetzt; die Ontologie folgt.

## Entscheidungen und offene Fragen

Entscheidungen mit Begründung: [`docs/decisions.md`](docs/decisions.md). Offene Fragen und
geplante Arbeit stehen als [Issues](https://github.com/kogn-io/dms-taxonomy/issues).

## Bauen und prüfen

```sh
pip install rdflib
python3 tools/build.py              # prüft die Vokabulare und erzeugt _site/
python3 tools/build.py --check-only # nur prüfen
```

Der Workflow `.github/workflows/pages.yml` prüft jeden Push und Pull Request und
veröffentlicht `main` auf GitHub Pages.

## Bearbeiten

Die Turtle-Dateien in `vocab/` sind die maßgebliche Fassung. Externe Editoren wie
[Intentional Arrangement SKOS](https://github.com/jesstalisman-ia/intentional-arrangement-skos)
eignen sich zum Prüfen, Visualisieren und für Crosswalks; das Ergebnis wird als Turtle
zurückgeschrieben.
