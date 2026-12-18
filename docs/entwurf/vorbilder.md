# Vorbilder und Wiederverwendung für das Zielmodell

Stand 2026-12-17. Ergebnis von drei Recherchen zu Schriftgutverwaltung, Ontologien und
wiederverwendbaren Vokabularen. Mit [G] markierte Aussagen stammen aus dem Gedächtnis und sind
nicht an einer Quelle geprüft.

## Ergebnis in Kürze

- **Eigenbau bleibt:** Verhältnis, Leistung (Pflicht/Anspruch), Gestaltungsfrist, Termin,
  Gegenstand, Verwendung, Rechtsgrund und die Beziehungen begründet/ändert/beendet/erfüllt hat
  kein Vorbild.
- **Verknüpfen, nicht importieren:** RiC-O und PROV-O für einige Klassen und Bezüge, DCTERMS für
  Dokument-Metadaten. Die Verknüpfung steht in einer eigenen Alignment-Datei, nicht in den
  Turtle-Dateien der Taxonomie.
- **Verweisen:** schema.org und die E-Rechnung (EN 16931) liefern Abgleiche für Beträge,
  Fälligkeit und Rechnungsarten.
- **Verworfen:** PIMO (seit 2013 ungepflegt), LKIF (alt, schwer; nur als Beleg für E22), ODRL
  (Nutzungsrechte, nicht Forderungen), FIBO (auf Finanzprodukte zugeschnitten).

## Schriftgutverwaltung: xdomea und MoReq2010

Quellen: xdomea 4.0.0 (KoSIT, 8.11.2024),
<https://www.xrepository.de/api/xrepository/urn:xoev-de:xdomea:kosit:standard:xdomea_4.0.0:dokument:Spezifikation_zu_xdomea_4.0.0>;
MoReq2010 Vol. 1 v1.1, <https://www.moreq.info/files/moreq2010_vol1_v1_1_en.pdf>.

- **Zusammengesetztes Kennzeichen:** Aktenzeichen = Kennzeichen des Aktenplans + Ordnungsnummer;
  Vorgangs- und Geschäftszeichen hängen weitere Teile an. Das entspricht der festen
  Zitierreihenfolge aus E23; unser Namensmerkmal ersetzt die Ordnungsnummer.
- **Metadaten am Aktenplanpunkt:** Kennzeichen, Inhaltsangabe, Gültigkeit, Stilllegung, Verweis
  auf eine Nachbareinheit, Aufbewahrungsdauer, Aussonderungsart. Gültigkeit und Stilllegung
  decken wir mit `owl:deprecated` und `dcterms:isReplacedBy` ab.
- **Ebenen:** Akte–Vorgang–Dokument als Regelfall, weniger und mehr Ebenen erlaubt; deckt sich
  mit E16. Akte entspricht unserem Ding oder Verhältnis, nicht dem Bereich.
- **Abweichung:** xdomea legt Dokumente nur auf der untersten Ebene ab; bei uns liegen sie auch
  direkt am Ding oder Verhältnis (die Police am Auto).
- **Aufbewahrung:** xdomea hängt die Frist an den Aktenplanpunkt, Beginn ist immer das Schließen
  der Akte. MoReq2010 kennt einen benannten Auslöser für den Fristbeginn (Datum am Dokument,
  Schließen, ein Metadatum) und genau einen Plan je Objekt. Unser E6 nimmt das Späteste aus
  mehreren Fristen; das bleibt eine abgeleitete Sicht.
- **Nicht übernommen:** Aussonderung ans Archiv, Geschäftsgang, Federführung, Aufgabengliederung
  der Behörde, Pflicht zur laufenden Nummer.
- **Maschinenlesbar:** XSD und Codelisten (genericode) im XRepository, kein RDF.

## Ontologien: RiC-O, PROV-O, PIMO, Recht

Quellen: RiC-O 1.1 (22.05.2025, CC BY 4.0), <https://github.com/ICA-EGAD/RiC-O>; PROV-O
(W3C 2013), <https://www.w3.org/TR/prov-o/>; PIMO 1.3,
<http://www.semanticdesktop.org/ontologies/2007/11/01/pimo/>; LKIF-Core,
<https://github.com/RinkeHoekstra/lkif-core>; ODRL 2.2, <https://www.w3.org/TR/odrl-model/>.

| Unser Begriff | Entsprechung | Grad |
|---|---|---|
| Rechtsträger | `rico:Person`, `rico:CorporateBody` | exakt |
| Haushalt | `rico:Agent`; nicht `rico:Group`, die zwei oder mehr Akteure verlangt (Einpersonenhaushalt) | ähnlich |
| Akteur | `rico:Agent`, `prov:Agent` | ähnlich |
| Dokument | `rico:Record`; Datei/Papier `rico:Instantiation` | exakt/ähnlich |
| Vorgang | `rico:Activity`, `prov:Activity` | ähnlich |
| Termin | `rico:Event` | ähnlich |
| ersetzt | `prov:wasRevisionOf`, `dcterms:replaces` | exakt |
| gehört | `rico:hasOrHadOwner` | ähnlich |
| betrifft | `rico:affectsOrAffected` | ähnlich |
| Gestaltungsfrist | LKIF `Potestative_Right` (Gestaltungsrecht nach Hohfeld) | Beleg für E22 |
| Gegenstand, Verhältnis, Leistung | keine | – |

- RiC-O ordnet nach Herkunft und erlaubt mehrere Einordnungen eines Dokuments; den einen
  Ablageort (E11) hat es nicht. Darum nur Verknüpfung über `rdfs:subClassOf`.
- „begründet“ als `prov:wasGeneratedBy` wäre ein Fehlmodell: PROV beschreibt Herkunft, nicht
  Rechtswirkung.

## Vokabulare: DCTERMS, schema.org, E-Rechnung

Quellen: DCMI Terms 2020-01-20,
<https://www.dublincore.org/specifications/dublin-core/dcmi-terms/>; schema.org V30.1,
<https://schema.org/Invoice>; Peppol-Codeliste UNTDID 1001,
<https://docs.peppol.eu/poac/om/om-tdd/trn-tdd/codelist/>.

| Unser Begriff | Übernahme |
|---|---|
| ersetzt | Unterproperty von `dcterms:replaces` |
| Anlage zu | Unterproperty von `dcterms:isPartOf` |
| Antwort auf, betrifft | Unterproperty von `dcterms:references` |
| Nachtrag zu, Exemplar von (E18) | eigene Properties, Unterproperty von `dcterms:relation` |
| Belegdatum (E12) | `dcterms:issued` mit `xsd:date` |
| Dokumenttyp | `dcterms:type` auf unser SKOS-Konzept |
| Betrag, Fälligkeit, Zeitraum | eigene Properties, `skos:closeMatch`/`rdfs:seeAlso` auf `schema:MonetaryAmount`, `schema:paymentDueDate` |

- schema.org nicht als Basis: Domains hängen an Typen (Fälligkeit nur an Invoice),
  `billingPeriod` ist eine Dauer statt eines Zeitraums, Immobilie ist ein Ort und Fahrzeug ein
  Produkt (kein gemeinsamer Gegenstand), kein Vertrag, häufige Versionen.
- **E-Rechnung (XRechnung 3.0.x, 4.0 angekündigt):** Fälligkeit (BT-9), Abrechnungszeitraum
  (BT-73/74), Vertragsreferenz (BT-12, führt zum Verhältnis) und Bestellreferenz (BT-13) stehen
  in der Rechnung selbst; ein Agent muss sie nicht erraten. Rechnungsarten nach UNTDID 1001
  (380 Rechnung, 381 Gutschrift, 384 korrigierte Rechnung [G]) gibt es nur als genericode, nicht
  als SKOS; Verweis darum über `skos:notation`.

## Technische Annahmen für die Ontologie

- [Annahme] Eigene Alignment-Datei mit `rdfs:subClassOf` auf RiC-O und PROV-O und
  `rdfs:subPropertyOf` auf DCTERMS; die Taxonomie-Dateien bleiben frei davon.
- [Annahme] Rechnungs-Dokumenttypen tragen eine Notation nach UNTDID 1001; eine Tabelle
  „E-Rechnung → Modell“ kommt mit Issue #4 oder #5.
- [Annahme] E22 bekommt den Hinweis auf das Gestaltungsrecht als Beleg.
