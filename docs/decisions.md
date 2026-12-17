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

## E9 Zweite Schicht: Dinge im Leben, Dokumente als Belege

Neben der Ablage beschreibt die Taxonomie, was aus Dokumenten folgt. Dazu kommen eigenständige,
miteinander verknüpfte Vokabulare: Verhältnisarten (Vertrag, Mitgliedschaft, gesetzliches
Verhältnis), Frist- und Pflichtarten (auch wiederkehrende wie die Hauptuntersuchung),
Gegenstandsarten und Vorgangsarten. Ein Agent legt die konkreten Dinge an und hängt Dokumente als
Belege daran. Das Zielmodell wird jetzt vollständig entworfen; ein Agent darf es gestuft nutzen.
Gegenstände gehören zur ersten Stufe, weil Fristen wie Hauptuntersuchung oder Wartung an keinem
Vertrag hängen. Skizze: `docs/entwurf/skizze.html`; ein Review mit offenen Befunden steht aus.

## E10 Nur Arten, keine Instanzen

Die Vokabulare enthalten Arten („Kfz-Versicherung“, „Fahrzeug“), nie konkrete Dinge, Verträge,
Organisationen oder Personen (vgl. E3). Ob auf externe Verzeichnisse bekannter Organisationen
verwiesen wird, klärt #10.

## E11 Ein Ablageort je Dokument, abgeleitet vom Ding

Jedes Dokument hat genau einen physischen Ablageort; das Ding gehört in den Pfad
(Organisation / Bereich / Ding / Zeit). Ein Dokument erbt seinen Ort vom Ding oder Verhältnis, an
dem es hängt: Die Kfz-Police liegt beim Auto, die Handwerkerrechnung beim Gebäude (entscheidet #1).
Nur Dokumente ohne Ding bekommen ihren Bereich direkt. Der Bereich eines Dings folgt aus seiner
Verwendung, nicht aus seiner Art: Eine Immobilie kann bewohnt oder vermietet sein. Offen ist, ob
Eigentum wie Immobilien grundsätzlich unter Vermögen eingeordnet wird und die Verwendung nur ein
Merkmal ist, und was bei einem Wechsel der Verwendung mit dem Ordner geschieht.

## E12 Zeit im Ordner bedeutet Belegdatum

Belegdatum ist das Ausstellungsdatum auf dem Dokument. Fehlt es, gibt es keinen Ersatzwert; wie
ein System dann vorgeht (etwa den Nutzer fragen), ist Ablauf und nicht Teil der Taxonomie. Die
Zeitgliederung hängt von der Art ab: keine für Dauerdokumente (Vertrag, Police, Urkunde), Jahr oder
Monat (etwa Kassenbons). Offen ist, ob sie am Dokumenttyp oder am Bereich hängt. Steuerliche
Zeiträume (Zahlungs- oder Leistungsdatum) ergeben sich aus Bezügen zwischen Belegen und werden als
Sicht erzeugt.

## E13 Privat und geschäftlich ist Verwendung

Ein Dokument kann mehrere steuerliche Verwendungen haben, etwa eine Handwerkerrechnung am
selbst bewohnten Haus, die anteilig betrieblich genutzt wird. Für die Aufbewahrung gilt die
längste Frist aller Verwendungen; E6 wird daraufhin überarbeitet. Buchhaltung im Einzelnen
(Anteile, Gewinnermittlungsart, Steuerzeiträume, Konten) ist ein eigenes Thema (#4).

## E14 Oberste Ablageebene ist der Rechtsträger

Der Ablagebaum teilt sich oben nach Rechtsträger, nicht nach privat und geschäftlich. Eine
Privatperson, ein Freiberufler und ein Einzelunternehmer sind dieselbe natürliche Person und
teilen sich einen Stamm. Einen eigenen Stamm bekommt jede juristische Person (GmbH, UG, AG,
eingetragener Verein) und jede rechtsfähige Personengesellschaft (GbR, OHG, KG,
Partnerschaftsgesellschaft). Der Stamm der natürlichen Personen ist der Haushalt; er ist kein
Rechtsträger, sondern bündelt die Personen, damit gemeinsame Verträge einen Ort haben.

Unter dem Stamm folgt der Bereich, abgeleitet aus der Art des Dings, darunter das Ding und
die Verhältnisse, die daran hängen: Haushalt › Mobilität › Auto › Kfz-Versicherung. So liegt
alles zu einem Ding an einer Stelle. Ein gemischt genutztes Fahrzeug liegt einmal im Baum; ob
und zu welchem Anteil es betrieblich ist, sagt die Facette Verwendung (E13). Was Freiberufler und Gewerbetreibende unterscheidet (Gewerbeanmeldung,
Buchführungspflicht), sind Pflichten, die von Merkmalen des Akteurs abhängen, kein eigener
Stamm. Die Module der Taxonomie (E2) bleiben: Sie sagen, welche Arten für wen relevant sind,
nicht, wo ein Ordner liegt.

Offen: wohin laufende Belege eines Dings kommen, die die Buchhaltung als Stapel braucht
(etwa Tankbelege), und wie ein Ablagesystem einem Prüfer nur die betrieblichen Unterlagen
zeigt.

## Offene Fragen

Offene Fragen und geplante Arbeit stehen als Issues im Repository:

- #2 Zweite Ebene des Moduls Privathaushalt
- #3 Lizenz für Vokabulare und Code
- #4 Facette Steuerbezug mit Crosswalk zu Anlagen und SKR03/04
- #5 Facette Status und Aufbewahrungsfristen
- #6 Modul Geschäft-Kern
- #7 Erweiterung Einzeltätigkeit
- #8 Graph-Ansicht im Viewer
- #9 w3id-Weiterleitung beantragen
- #10 Bekannte Organisationen über eine externe Referenz zuordnen
