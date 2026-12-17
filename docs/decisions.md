# Entscheidungen

## E1 Facetten statt eines einzigen Baums

Der erste Entwurf mischte Lebensbereich, Dokumenttyp, Gegenpartei, Steuerzweck und Lebenszyklus
in einer Hierarchie. Dadurch hätte ein Dokument mehrere Ablageorte (Handwerkerrechnung: Wohnen
und Steuern). Der Baum ordnet deshalb nur nach Lebensbereich bzw. Funktion (vgl. ISO 15489:
Gliederung nach Funktionen); Dokumenttyp, Gegenpartei, Steuerbezug und Status sind Facetten.

Folgen: „Behörden“ ist eine Gegenpartei, „Verträge & Abos“ ein Dokumenttyp, „Archiv“ ein Status.

## E2 Module: privater Kern, Geschäft als Kern plus Erweiterungen

Der private Teil muss ohne Selbstständigkeit nutzbar sein. Der Geschäftsteil wird nicht für
Freiberufler zugeschnitten, sondern als Kern für jede Geschäftstätigkeit; Rechtsformen ergänzen
ihn. Eine Person kann mehrere Tätigkeiten oder Unternehmen haben.

## E3 Akteure gehören nicht in die Taxonomie

Personen, Haushalte und Unternehmen sind Akteure. Ein Dokument wird einem oder mehreren Akteuren
zugeordnet (n:m). So sind WG, Familie, Kommune oder eine Person mit mehreren Firmen abgedeckt.

## E4 Unabhängig vom Familienstand

Die Struktur hängt nicht davon ab, ob Menschen verheiratet sind. Ehe, Lebenspartnerschaft oder
Lebensgemeinschaft sind Beziehungen zwischen Akteuren; als Thema erscheinen sie nur dort, wo sie
Dokumente erzeugen (Urkunden, Verträge, Zusammenveranlagung).

## E5 Steuerbezug als Markierung

„Steuern“ umfasst nur den Austausch mit dem Finanzamt (Erklärungen, Bescheide). Steuerlich
relevante Belege bleiben in ihrem Lebensbereich und bekommen eine Markierung, die später auf
Anlagen der Steuererklärung bzw. SKR03/04-Konten gemappt wird.

## E6 Aufbewahrungsfristen hängen am Dokumenttyp

Fristen (z. B. 8 Jahre für Buchungsbelege seit 2025, 10 Jahre für Bücher und Abschlüsse,
6 Jahre für Geschäftsbriefe) werden dem Dokumenttyp zugeordnet, nicht einem Ordner.

## E7 IRIs

Basis `https://w3id.org/kognio/dms/`, je Modul ein Pfad (`private/`, `doctype/`, …).
Die Slugs sind englisch und sprachneutral lesbar; Labels gibt es auf Deutsch und Englisch.
Die w3id-Weiterleitung wird beantragt, sobald die Struktur stabil ist. Jedes Konzept hat auf
der Page eine eigene Seite unter seinem Pfad als Ziel dieser Weiterleitung.

## E8 Turtle ist die Quelle, die Page wird erzeugt

`vocab/*.ttl` ist maßgeblich. `tools/build.py` prüft die Dateien und erzeugt den Viewer; GitHub
Pages veröffentlicht per Actions aus `main`, ohne eigenen Branch. Externe Editoren werden nicht
eingebunden, sondern als Werkzeug genutzt (Intentional Arrangement SKOS steht unter einer
größenabhängigen Lizenz).

## Offene Fragen

- **Versicherungen:** Entwurfsregel „gehört zum abgesicherten Bereich“ (Kranken → Gesundheit,
  Kfz → Mobilität, Hausrat → Wohnen); unter „Versicherungen“ bleibt der Rest. Alternative: alle
  Policen unter „Versicherungen“, weil Menschen sie dort suchen.
- **Zweite Ebene** des privaten Moduls.
- **Lizenz** der Vokabulare (z. B. CC BY 4.0) und des Codes.
- **Facetten Steuerbezug und Status/Frist** ausarbeiten.
- **Geschäft-Kern** und Erweiterung Einzeltätigkeit.
- **Graph-Ansicht** im Viewer.
