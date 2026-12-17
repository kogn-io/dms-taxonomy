# Entwurf: gesetzliche Aufbewahrungsfristen je Dokumenttyp (Issue #5)

Stand der Recherche: 2026-12-17. Recherche als Grundlage für #5; noch nicht ins Vokabular übernommen.
Dokumenttypen aus `vocab/facet-doctype.ttl` (15 Konzepte). Schreibweise nach E25: **Dauer + Startereignis**.

## 0. Prüfstatus der Quellen (ehrlich)

| Quelle | Primär geprüft? |
|---|---|
| § 147 AO https://www.gesetze-im-internet.de/ao_1977/__147.html | ja (Abs. 1, 3, 4, Fußnote zu Art. 97 §§ 19a, 19b, 37 EGAO) |
| § 257 HGB https://www.gesetze-im-internet.de/hgb/__257.html | ja (Abs. 1–5) |
| § 14b UStG https://www.gesetze-im-internet.de/ustg_1980/__14b.html | ja für Abs. 1 Sätze 1–4 und Satz „Nichtunternehmer, § 14 Abs. 2 Satz 2 Nr. 3 → zwei Jahre“; **Fristbeginn der Zweijahresfrist nur aus Sekundärquellen** (Ende des Kalenderjahres der Rechnungsausstellung) |
| Art. 97 § 19a EGAO https://www.gesetze-im-internet.de/aoeg_1977/art_97__19a.html | ja (Abs. 1–3); Änderung von Abs. 3 durch Art. 17 G. v. 22.12.2025 über https://www.buzer.de/gesetz/1652/al233399-0.htm (Sekundärquelle) |
| § 41 EStG https://www.gesetze-im-internet.de/estg/__41.html | ja (Abs. 1 Satz 9, Lohnkonto) |
| § 28f SGB IV https://www.gesetze-im-internet.de/sgb_4/__28f.html | ja |
| § 50 Abs. 8 EStDV https://www.gesetze-im-internet.de/estdv_1955/__50.html | ja |
| § 169 AO https://www.gesetze-im-internet.de/ao_1977/__169.html | ja (Dauer 1/4/5/10 Jahre); **§ 170 AO (Fristbeginn, Anlaufhemmung) nicht abgerufen** |
| § 22 UStG https://www.gesetze-im-internet.de/ustg_1980/__22.html | ja (nur 10 Jahre für Sonderfälle § 18 Abs. 4c–4e, 18i–18k, 21a; kein Bezug zu Privathaushalt) |
| **GoBD (BMF)** | **nein**: bundesfinanzministerium.de lieferte HTTP 503. Randziffern nicht selbst geprüft. Bekannt aus Sekundärquellen: GoBD vom 28.11.2019, geändert 2024 und am 14.07.2025 (E-Rechnung). **Vor Übernahme ins Vokabular die Rz. zu Aufbewahrung gegen das PDF prüfen.** |
| Übrige Aussagen zur Auslegung (EÜR, Verträge, Dauerverhältnisse, Empfehlungen) | Sekundärquellen/Praxis, jeweils als solche markiert |

## 1. Kernregeln (Primärquelle)

**Fristen nach § 147 Abs. 3 Satz 1 AO / § 257 Abs. 4 HGB (Fassung ab 01.01.2025):**

| Unterlagenart | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| Bücher, Aufzeichnungen, Inventare, Jahresabschlüsse, Lageberichte, Eröffnungsbilanz, Organisationsunterlagen (Nr. 1) | 10 Jahre | Schluss des Kalenderjahres der letzten Eintragung bzw. der Aufstellung/Feststellung des Abschlusses | § 147 Abs. 1 Nr. 1, Abs. 3, 4 AO; § 257 Abs. 1 Nr. 1, Abs. 4, 5 HGB |
| Buchungsbelege (Nr. 4) | **8 Jahre** (zuvor 10) | Schluss des Kalenderjahres, in dem der Beleg entstanden ist | § 147 Abs. 1 Nr. 4, Abs. 3, 4 AO; § 257 Abs. 1 Nr. 4, Abs. 4, 5 HGB |
| Empfangene Handels-/Geschäftsbriefe (Nr. 2), Wiedergaben abgesandter (Nr. 3), sonstige steuerlich bedeutsame Unterlagen (Nr. 5) | 6 Jahre | Schluss des Kalenderjahres des Empfangs bzw. Absendens bzw. der Entstehung | § 147 Abs. 1 Nr. 2, 3, 5, Abs. 3, 4 AO; § 257 Abs. 1 Nr. 2, 3, Abs. 4, 5 HGB |
| Rechnungen (Doppel ausgestellter, alle erhaltenen) beim Unternehmer | 8 Jahre | Schluss des Kalenderjahres der Rechnungsausstellung; § 147 Abs. 3 AO bleibt unberührt | § 14b Abs. 1 Satz 1, 3 UStG |
| Rechnung/Beleg bei Nichtunternehmer-Leistungsempfänger, Leistung nach § 14 Abs. 2 Satz 1 Nr. 3 UStG (Werklieferung/sonstige Leistung im Zusammenhang mit einem Grundstück) | **2 Jahre** | Schluss des Kalenderjahres der Rechnungsausstellung (nur Sekundärquelle) | § 14b Abs. 1 Satz 5 UStG (der Seitentext nennt „§ 14 Abs. 2 Satz 2 Nr. 3“ in der Zusammenfassung des Abrufwerkzeugs; inhaltlich ist die Grundstücks-Leistung gemeint, **Absatz-/Satzzählung am Gesetzestext nachprüfen**) |
| Lohnkonto | bis Ablauf des 6. Kalenderjahres nach der letzten eingetragenen Lohnzahlung | Jahr der letzten Lohnzahlung | § 41 Abs. 1 Satz 9 EStG |
| Entgeltunterlagen, Beitragsabrechnungen/-nachweise (Arbeitgeber) | bis Ablauf des Kalenderjahres, das auf die letzte Betriebsprüfung folgt | letzte Prüfung nach § 28p SGB IV; Privathaushalte als Arbeitgeber nach Satz 2 ausgenommen | § 28f Abs. 1 SGB IV |
| Zuwendungsbestätigung (Spendenquittung) beim Spender | 1 Jahr | Bekanntgabe der Steuerfestsetzung | § 50 Abs. 8 Satz 2 EStDV |

**Ablaufhemmung** (§ 147 Abs. 3 Satz 5 AO): Die Frist läuft nicht ab, „soweit und solange die Unterlagen für Steuern von Bedeutung sind, für welche die Festsetzungsfrist noch nicht abgelaufen ist“; § 169 Abs. 2 Satz 2 AO gilt nicht. Festsetzungsfrist nach § 169 Abs. 2 AO: 4 Jahre (Regel), 5 Jahre (leichtfertige Verkürzung), 10 Jahre (Hinterziehung). Beginn nach § 170 AO (nicht geprüft, i. d. R. Ende des Kalenderjahres der Steuerentstehung bzw. spätere Anlaufhemmung bei Abgabe). Folge für das Modell: Das **Ende** ist nie nur „Dauer ab Startereignis“, sondern das spätere von Fristende und Festsetzungsende. Das passt zu E6, das Ereignis „Ende der Festsetzungsfrist“ ist aber ein dritter Maßstab neben „Dokumenttyp-Frist“ und „Bindung“.

**Weitere Primärbefunde:**
- Kürzere Fristen nach außersteuerlichen Gesetzen ändern § 147 AO nicht (Abs. 3 Satz 2). Außersteuerliche Fristen sind für uns nicht gefragt.
- Empfangene/abgesandte Lieferscheine, die keine Buchungsbelege sind: Frist endet mit Erhalt bzw. Versand der Rechnung (Abs. 3 Satz 3, 4). Kein Dokumenttyp im Vokabular, aber Sonderfall von „Zahlungsbeleg/Rechnung“.
- Wiedergabe statt Original zulässig (Abs. 2), nicht für Jahresabschluss/Eröffnungsbilanz und bestimmte Zollunterlagen. Betrifft nicht den Dokumenttyp, sondern Form.

## 2. BEG IV: 8 Jahre und Übergangsregel

- § 147 Abs. 3 Satz 1 AO und § 257 Abs. 4 HGB nennen für Buchungsbelege jetzt 8 Jahre; § 14b Abs. 1 UStG ebenfalls 8 Jahre (alle geprüft).
- Gesetz: Viertes Bürokratieentlastungsgesetz, G. v. 23.10.2024, BGBl. 2024 I Nr. 323 (Datum/Fundstelle aus Suchergebnis zu Art. 3 Nr. 2 und 5, Angabe daher nur als Hinweis; gesetzliche Zählung bitte im BGBl. prüfen).
- **Übergangsregel Art. 97 § 19a Abs. 2 EGAO (geprüft):** Die Fassung ab 01.01.2025 gilt erstmals für **alle** Unterlagen, deren Frist nach der bis 31.12.2024 geltenden Fassung am Stichtag noch nicht abgelaufen war. Die Annahme „gilt nur für Belege ab 2025“ ist **falsch**. Beispiel: Ein Beleg von 2016 hätte nach alter Frist bis 31.12.2026 gelaufen; nach neuer Frist endet er mit Ablauf von 2024 (8 Jahre ab Ende 2016) und war am Stichtag 31.12.2024 nach altem Recht noch nicht abgelaufen, also gilt die neue Frist: er darf ab 01.01.2025 vernichtet werden (vorbehaltlich Ablaufhemmung). Für das Vokabular heißt das: 8 Jahre ohne Stichtagsstaffel; das Datum ist eine abgeleitete Sicht.
- **Ausnahme Kreditinstitute, Versicherungsunternehmen unter Versicherungsaufsicht, Wertpapierinstitute:** 10 Jahre für Buchungsbelege (§ 147 Abs. 3 Satz 1 AO a. F. gilt nach Art. 97 § 19a Abs. 3 EGAO weiter; § 257 Abs. 4 Satz 2 HGB). Abs. 3 wurde durch Art. 17 G. v. 22.12.2025 (BGBl. 2025 I Nr. 369) neu gefasst; zuvor Übergang nur bis 01.01.2026 (Sekundärquelle buzer.de). **Für die Taxonomie irrelevant**, solange keine Banken/Versicherer als Rechtsträger vorgesehen sind (E3: Akteure sind keine Konzepte).
- Wo Sekundärquellen „ab 2027“ o. ä. nennen, ist das nicht belegt; ignoriert.

## 3. Tabelle je Dokumenttyp

Legende Spalten: **U** = Unternehmer mit Buchführung/Bilanz (Kaufmann, § 238 HGB, § 140/141 AO) · **S** = Selbstständiger ohne Bilanz (EÜR § 4 Abs. 3 EStG, Freiberufler, Kleingewerbe; nur AO, nicht HGB) · **P** = Privatperson · **E** = Empfehlung, keine Pflicht.
Fristende immer: **späteres von** Fristablauf und Ablaufhemmung (§ 147 Abs. 3 Satz 5 AO) und den Bindungen aus E6.

### 3.1 `dt:contract` Vertrag
| Fall | Dauer | Startereignis | Grundlage | Anmerkung |
|---|---|---|---|---|
| U | 6 Jahre (Handelsbrief) | Schluss des Kalenderjahres des Empfangs/Absendens der Vertragsurkunde bzw. Vertragskorrespondenz | § 257 Abs. 1 Nr. 2/3, Abs. 4, 5 HGB; § 147 Abs. 1 Nr. 2/3, Abs. 3, 4 AO | Vertrag ist Handelsbrief, wenn er ein Handelsgeschäft betrifft (§ 257 Abs. 2 HGB). |
| U | 8 Jahre | Schluss des Kalenderjahres der Entstehung | § 147 Abs. 1 Nr. 4 AO | nur, wenn der Vertrag **selbst Buchungsbeleg** ist (etwa Kaufvertrag/Leasingvertrag als Grundlage einer Buchung). Praxisregel, nicht gesetzlich eindeutig. |
| S | 6 Jahre | Schluss des Kalenderjahres | § 147 Abs. 1 Nr. 2/3 bzw. Nr. 5 AO | Ob „Geschäftsbrief“ nach AO bei EÜR-Pflichtigen greift: h. M. ja; Primärquelle (GoBD) nicht geprüft. |
| P | keine Pflicht | – | – | Ausnahme Verwendung: wird der Vertrag steuerlich bedeutsam (Vermietung, Kapitalanlage, Haltefrist § 23 EStG) → Nr. 5/Bindung (E6, E13). |
| E | solange Vertrag läuft + 3 Jahre (Verjährungsorientierung) | Ende des Vertragsverhältnisses | – | Verjährung § 195, 199 BGB wäre Anspruchsfrist, gehört zu den Arten. Als Empfehlung hier nur Hinweis. Verträge mit Dauerwirkung (Lebens-/Rentenversicherung, Kauf Immobilie, Darlehen, Erbschaft): unbefristet/bis Ende der Bindung. |

**Unscharf:** Wann beginnt die Frist bei Dauerverträgen? Gesetz: Kalenderjahr „des Empfangs/der Entstehung“ → Vertragsabschluss. Praxis/Literatur: Ende des Kalenderjahres, in dem der Vertrag endet (Sekundärquelle, nicht geprüft). Taxonomie muss festlegen, welches Startereignis „Vertragsende“ vs. „Vertragsschluss“ gilt.

### 3.2 `dt:policy` Versicherungsschein (broader contract)
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U | wie Vertrag (6 Jahre, ggf. 8 wenn Beleg für Prämienbuchung) | wie Vertrag | § 257 Abs. 1 Nr. 2/3 HGB; Nr. 4 |
| S | wie Vertrag | wie Vertrag | § 147 AO |
| P | keine Pflicht | – | – |
| E | Vertragslaufzeit + mehrere Jahre; Lebens-/Renten-/Berufsunfähigkeitsversicherung unbefristet | Ende des Vertrags | – |

Betriebliche Steuerrelevanz: Prämien sind Betriebsausgaben (Nr. 4 am Zahlungsbeleg), die Police selbst ist Nr. 5 oder Handelsbrief.

### 3.3 `dt:general-terms` AGB
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U/S | folgt dem Vertrag (6 Jahre als Anlage zum Handelsbrief) | wie Vertrag | § 257 Abs. 1 Nr. 2/3 HGB; § 147 AO |
| P | keine Pflicht | – | – |
| E | in der bei Vertragsschluss geltenden Fassung bis Vertragsende + Verjährung | Vertragsende | – |

**Unscharf:** AGB sind selten eigene Belege; sie hängen am Vertrag. Frist ableiten über `skos:broader`/Bindung statt eigener Frist? → Frage an die Modellierung (siehe 6).

### 3.4 `dt:invoice` Rechnung
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U (Ein- und Ausgang) | **8 Jahre** | Schluss des Kalenderjahres der Rechnungsausstellung (UStG) bzw. der Belegentstehung (AO/HGB) | § 14b Abs. 1 UStG; § 147 Abs. 1 Nr. 4, Abs. 3, 4 AO; § 257 Abs. 1 Nr. 4, Abs. 4, 5 HGB |
| S (EÜR, Freiberufler, Kleinunternehmer?) | **8 Jahre für Rechnungen** | wie oben | § 14b Abs. 1 UStG gilt für **Unternehmer** unabhängig von der Gewinnermittlung (Wortlaut geprüft). Ob **Kleinunternehmer** (§ 19 UStG) § 14b erfüllen müssen: nicht geprüft; offen. |
| S (sonstige Betriebsausgabenbelege ohne Rechnung) | 6 Jahre | Schluss des Kalenderjahres der Entstehung | § 147 Abs. 1 Nr. 5 AO | Praxis; Auslegung Nr. 4 vs. 5 bei EÜR ist in Sekundärquellen uneinheitlich, GoBD-Rz. ungeprüft. |
| P (Bau/Grundstück) | **2 Jahre** | Schluss des Kalenderjahres der Rechnungsausstellung (nur Sekundärquelle) | § 14b Abs. 1 Satz 5 UStG i. V. m. § 14 Abs. 2 Nr. 3 UStG | Pflicht des **Leistungsempfängers**, der nicht Unternehmer ist oder die Leistung nicht unternehmerisch nutzt. Gegenstand: Rechnung oder Beleg, nicht „Baumarkteinkauf“. Verstoß = Ordnungswidrigkeit (Sekundärquelle, bis 500 €). Hinweispflicht des Leistenden § 14 Abs. 4 Nr. 9 UStG (geprüft als Verweis). |
| P (sonst) | keine Pflicht | – | – | Ausnahme: Rechnung als Beleg für Steuerermäßigung, Abschreibung, Werbungskosten; dann Verwendung/Bindung nach E6, E13. |
| E | siehe 5 | | | |

**Unscharf:** Eine Rechnung an einen Privathaushalt, die zugleich anteilig betrieblich genutzt wird (E13): 8 Jahre überschreiben 2 Jahre (längste Frist). Umgekehrt braucht die Rechnung beim Privaten **ohne** Unternehmerbezug für Bau/Grundstück 2 Jahre, nicht 8.

### 3.5 `dt:reminder` Mahnung (broader invoice)
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U/S | 6 Jahre (Handelsbrief, Korrespondenz); 8 Jahre, wenn sie Buchungsbeleg ist (z. B. Buchung von Mahngebühren/Verzugszinsen) | Schluss des Kalenderjahres des Empfangs/Absendens bzw. der Entstehung | § 257 Abs. 1 Nr. 2/3 HGB; § 147 Abs. 1 Nr. 2/3 bzw. Nr. 4 AO |
| P | keine Pflicht | – | – |
| E | bis Forderung beglichen + 3 Jahre | Zahlung | – |

**Unscharf:** Das Vokabular ordnet Mahnung unter Rechnung (`skos:broader`). Rechtlich ist sie Handelsbrief (6 Jahre), nicht Rechnung (8 Jahre), es sei denn, sie wird gebucht. Vererbung der Rechnungsfrist wäre hier falsch.

### 3.6 `dt:receipt` Zahlungsbeleg (Quittung, Kassenbon)
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U | 8 Jahre | Schluss des Kalenderjahres der Belegentstehung | § 147 Abs. 1 Nr. 4 AO; § 257 Abs. 1 Nr. 4 HGB |
| S | 8 Jahre (wenn Kleinbetragsrechnung/Rechnung: § 14b UStG), sonst 6 Jahre | wie oben | § 14b UStG; § 147 Abs. 1 Nr. 4 bzw. 5 AO |
| P | keine Pflicht; bei Bau/Grundstücksleistung 2 Jahre | Schluss des Kalenderjahres der Rechnungsausstellung | § 14b Abs. 1 Satz 5 UStG (Beleg) |
| E | Garantiefall, Steuerabzug § 35a EStG (Nachweis auf Verlangen) bis Bescheid bestandskräftig | Bekanntgabe des Bescheids | – |

**Unscharf:** „Zahlungsbeleg“ umfasst Quittung (Nachweis Zahlung) und Kassenbon (oft zugleich Kleinbetragsrechnung nach § 33 UStDV bis 250 €). Dann ist er rechtlich Rechnung → § 14b UStG, auch beim Privatmann bei Bau/Grundstück. Die Taxonomie müsste entweder zwei Typen trennen oder die Frist an Verwendung/Bindung hängen.

### 3.7 `dt:statement` Abrechnung (Kontoauszug, Gehaltsabrechnung, Nebenkostenabrechnung, Jahresabrechnung Strom)
Sammeltyp mit **verschiedenen** Rechtsfolgen; Konzept müsste in Unterarten oder Bindung gespalten werden.

| Unterart / Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| Kontoauszug, U | 8 Jahre (Buchungsbeleg) | Schluss des Kalenderjahres der Belegentstehung | § 147 Abs. 1 Nr. 4 AO; § 257 Abs. 1 Nr. 4 HGB (Einordnung Kontoauszug = Buchungsbeleg: Praxis/GoBD, Rz. ungeprüft) |
| Kontoauszug, S (EÜR) | 8 oder 6 Jahre | s. o. | Nr. 4 bzw. Nr. 5; uneinheitlich |
| Kontoauszug, P | keine Pflicht | – | – |
| Gehaltsabrechnung beim Arbeitgeber (U/S) | Lohnkonto: bis Ablauf des **6.** Kalenderjahres nach der letzten Lohnzahlung; Entgeltunterlagen: bis Ablauf des Jahres nach der nächsten Betriebsprüfung | Jahr der letzten Lohnzahlung bzw. letzte Prüfung nach § 28p SGB IV | § 41 Abs. 1 Satz 9 EStG; § 28f Abs. 1 SGB IV | Privathaushalt als Arbeitgeber von § 28f Abs. 1 Satz 1 SGB IV ausgenommen (Satz 2). Zusätzlich Lohnabrechnung als Buchungsbeleg (8 Jahre): in der Literatur uneinheitlich, nicht geprüft. |
| Gehaltsabrechnung beim Arbeitnehmer (P) | keine Pflicht | – | – (E: bis Rentenbeginn/Rentenbescheid) |
| Nebenkostenabrechnung, Vermieter | 6 Jahre (Nr. 5) bzw. 8 Jahre als Beleg, wenn Umsatzsteuer/Unternehmer | Schluss des Kalenderjahres | Nr. 5/Nr. 4 AO | Einordnung Vermietung (steuerfrei § 4 Nr. 12 UStG) nicht eindeutig; offen. |
| Nebenkostenabrechnung, Mieter (P) | keine Pflicht | – | – (E: 3 Jahre ab Ende des Abrechnungsjahres bzw. bis Abrechnung bestandskräftig) |
| Jahresabrechnung Strom/Gas/Wasser, U | 8 Jahre (Rechnung/Buchungsbeleg) | Ende des Kalenderjahres | § 14b UStG, § 147 Nr. 4 AO |
| Jahresabrechnung, P | keine Pflicht (Bau/Grundstück: Rechnung 2 Jahre nur wenn Leistung nach § 14 Abs. 2 Nr. 3) | – | – |

### 3.8 `dt:notice` Bescheid (Steuerbescheid, Leistungsbescheid, Bußgeldbescheid)
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U/S Steuerbescheide | 6 Jahre als sonstige Unterlage; **Ablaufhemmung** bis Ende der Festsetzungsfrist des betreffenden Steuerjahres | Schluss des Kalenderjahres der Entstehung/Bekanntgabe + Festsetzungsfrist | § 147 Abs. 1 Nr. 5, Abs. 3 Satz 5 AO; § 169 Abs. 2 AO | Bescheide sind amtlich, keine Handelsbriefe (Zuordnung zu Nr. 5 nur Auslegung). |
| P Steuerbescheid | keine gesetzliche Pflicht | – | – (E: bis zum nächsten Bescheid der Folgejahre bzw. 4–7 Jahre ab Ende des Veranlagungsjahres; Dauerwirkung etwa Feststellungsbescheid, Verlustvortrag: bis Verlustverbrauch + Festsetzungsfrist) |
| P Leistungsbescheid (Rente, Pflegegrad, Schwerbehinderung, Bafög) | keine Pflicht | – | – (E: unbefristet bzw. bis Ende der Leistung + mehrere Jahre) |
| P Bußgeldbescheid | keine Pflicht | – | – (E: bis bezahlt + Verjährung/Löschung im Register) |
| Bescheid mit Dauerwirkung (Grundsteuer, Feststellungsbescheide) | Frist hängt an Bindung, nicht am Typ | Ende der Wirkung | E6 |

### 3.9 `dt:application` Antrag
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U/S | 6 Jahre, wenn steuerlich bedeutsam (z. B. Fördermittel, Vorsteuervergütung) | Schluss des Kalenderjahres | § 147 Abs. 1 Nr. 5 AO | sonst Handelsbrief nur, wenn an Geschäftspartner |
| P | keine Pflicht | – | – (E: bis Bescheid bestandskräftig + Zeitraum möglicher Rückforderung) |

**Unscharf:** Antrag an die Behörde ist weder Handelsbrief noch Buchungsbeleg; Zuordnung zu Nr. 5 nur über „für die Besteuerung von Bedeutung“. Dokumenttyp allein reicht nicht; Verwendung (E13) entscheidet.

### 3.10 `dt:certificate` Bescheinigung/Nachweis/Zeugnis
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| Zuwendungsbestätigung (Spende), Spender | 1 Jahr | Bekanntgabe der Steuerfestsetzung | § 50 Abs. 8 Satz 2 EStDV |
| Lohnsteuerbescheinigung | keine gesetzliche Frist in § 41b EStG (geprüft); Arbeitgeber: Lohnkonto/Beleg 6 bzw. 8 Jahre; Arbeitnehmer: keine Pflicht (E: bis Veranlagung bestandskräftig) | – | § 41b EStG (negativer Befund) |
| Sonstige steuerlich bedeutsame Bescheinigung (U/S) | 6 Jahre | Schluss des Kalenderjahres | § 147 Abs. 1 Nr. 5 AO |
| Zeugnis, Abschluss, Qualifikation (P) | keine Pflicht | – | – (E: unbefristet) |
| Arbeitsunfähigkeits-/Versicherungs-Nachweis | keine Pflicht | – | – |

**Unscharf:** „Bescheinigung“ ist Sammelbegriff; Fristen hängen am Anlass (Spende, Lohn, Qualifikation), nicht am Typ.

### 3.11 `dt:civil-record` Urkunde (Personenstand)
Keine gesetzliche Aufbewahrungspflicht in AO/HGB/UStG. **E: unbefristet** (Nachweis Abstammung, Erbe, Rente, Namensführung); Startereignis entfällt. Keine Fristen aus Verhältnissen.

### 3.12 `dt:identity-document` Ausweisdokument
Keine Aufbewahrungspflicht in den hier gefragten Gesetzen. E: bis Ablauf der Gültigkeit bzw. Ersatzdokument; abgelaufene Ausweise vernichten (Personenausweis-/Passregelungen sind hier nicht geprüft und nicht Teil der Aufgabe). Dokumenttyp trägt eher **Gültigkeitsende als Ablaufdatum** (Gestaltungsfrist/Termin, E22) statt Aufbewahrungsfrist.

### 3.13 `dt:correspondence` Korrespondenz
| Fall | Dauer | Startereignis | Grundlage |
|---|---|---|---|
| U | 6 Jahre (Handelsbriefe empfangen; Wiedergabe abgesandter) | Schluss des Kalenderjahres des Empfangs/Absendens | § 257 Abs. 1 Nr. 2, 3, Abs. 2, 4, 5 HGB; § 147 Abs. 1 Nr. 2, 3 AO |
| S | 6 Jahre (Geschäftsbriefe), soweit Aufzeichnungspflicht nach Steuergesetz besteht | wie oben | § 147 Abs. 1 Nr. 2, 3 AO (Anwendung auf EÜR h. M., GoBD-Rz. ungeprüft) |
| P | keine Pflicht (Privatbrief ist kein Handelsbrief, § 257 Abs. 2 HGB) | – | – |
| Beleg-Eigenschaft | wenn Brief Buchungsbeleg ist (z. B. Bestellbestätigung, die gebucht wird): 8 Jahre | Entstehung | § 147 Abs. 1 Nr. 4 AO |
| E | 3 Jahre bei erledigter Angelegenheit; bei laufendem Streit bis Abschluss | Erledigung | – |

**Unscharf:** Nur Briefe, die ein Handelsgeschäft betreffen (§ 257 Abs. 2 HGB), unterliegen der Pflicht. E-Mails zählen, wenn geschäftsrelevant. Abgrenzung geschäftlich/privat → Verwendung (E13), nicht Typ.

### 3.14 `dt:termination` Kündigung (broader correspondence)
Wie Korrespondenz: U/S 6 Jahre ab Ende des Kalenderjahres des Zugangs/Absendens; P keine Pflicht. E: Nachweis des Zugangs bis Vertragsende + mehrere Jahre (Verjährung). Das Datum des Zugangs ist das Startereignis (nicht Kündigungsdatum). Zusatz: Kündigung kann Beleg einer Änderung der Buchung sein (z. B. Mietvertrag) → Nr. 4/Nr. 5 selten.

### 3.15 `dt:manual` Anleitung / Garantieschein
Keine Pflicht in AO/HGB/UStG. Gewährleistung/Garantie sind Verhältnisse und ausdrücklich nicht Teil dieses Auftrags (kommen später an die Arten). Für Anlagevermögen im Betrieb: Anschaffungsrechnung ist Beleg (3.4); Anleitung selbst keine Pflicht. E: Nutzungsdauer des Geräts.

## 4. Empfehlungen ohne Pflicht (privat), gesondert

Quellen: Sekundärliteratur/Praxis, nicht gesetzlich. Daher ausdrücklich als Empfehlung zu modellieren (Eigenschaft `Empfehlung` vs. `Pflicht`), mit Begründung statt Rechtsgrundlage.

| Unterlage | Empfehlung | Begründung (nicht Rechtsgrundlage) |
|---|---|---|
| Kontoauszüge (privat) | 3 Jahre ab Ende des Kalenderjahres | Verjährungsfrist § 195, 199 BGB (3 Jahre ab Jahresende); Nachweis Zahlung |
| Lohn-/Gehaltsabrechnungen (Arbeitnehmer) | bis Rentenbeginn bzw. unbefristet | Nachweis Rentenansprüche, Rentenversicherungsverlauf |
| Rentenunterlagen (Rentenbescheid, Versicherungsverlauf, Kontenklärung) | unbefristet | Nachweis von Ansprüchen |
| Steuerbescheide + Steuererklärung | 4–7 Jahre ab Ende des Veranlagungsjahres; bei Verlustvorträgen/Feststellungen bis Verbrauch + Festsetzungsfrist | § 169 AO (4 Jahre Regelfrist; 5/10 bei Leichtfertigkeit/Hinterziehung) |
| Spendenbescheinigungen | 1 Jahr nach Bekanntgabe (§ 50 Abs. 8 EStDV, ausnahmsweise Pflicht) | siehe 3.10 |
| Nachweise Handwerker-/Haushaltsnahe Leistungen (§ 35a EStG) | bis Steuerbescheid bestandskräftig | Nachweis auf Verlangen (Primärquelle § 35a nicht geprüft) |
| Rechnungen Bau/Grundstück (Privat) | 2 Jahre = **Pflicht** (§ 14b Abs. 1 Satz 5 UStG), nicht Empfehlung | siehe 3.4 |
| Versicherungspolicen | Vertragslaufzeit + 3 Jahre; Lebens-/Rentenversicherung unbefristet | |
| Personenstandsurkunden, Zeugnisse | unbefristet | |
| Kaufbelege Wertgegenstände | bis Verkauf/Haltefrist § 23 EStG + Festsetzung | Haltefrist ist keine Aufbewahrungsfrist (E22, Issue #5) |
| Nebenkostenabrechnung (Mieter) | 3 Jahre | Verjährung, Belegeinsicht |

## 5. Wo die handelsrechtlichen Kategorien nicht passen

Handelsrechtliche Kategorien: **Buch** (10 J.), **Buchungsbeleg** (8 J.), **Handelsbrief** (6 J.), **sonstige steuerlich bedeutsame Unterlage** (6 J., nur AO). Die Taxonomie bildet nach Dokumenttyp (Form/Funktion) ab, das Recht nach **Funktion im Buchführungsprozess**. Diese Achsen sind unabhängig:

- **Gleicher Typ, verschiedene Kategorie:** Eine Rechnung ist Buchungsbeleg (8 J.); die Mahnung dazu Handelsbrief (6 J.); der Vertrag Handelsbrief (6 J.), ggf. Buchungsbeleg. Die Kategorie hängt an der **Funktion** (wird es gebucht? Ist es Korrespondenz?), nicht am Typ.
- **Sammeltypen** (`statement`, `certificate`, `notice`) mischen Kategorien.
- **Buchungsbeleg-Begriff ist nicht abschließend gesetzlich definiert** (Auslegung durch GoBD, Rz. ungeprüft): Jeder Beleg, der einen Geschäftsvorfall belegt (Eingangs-/Ausgangsrechnung, Kontoauszug, Quittung, Lohnliste …).
- **Selbstständige ohne Bilanz:** HGB gilt nicht, AO schon, aber ob Nr. 4 (Buchungsbeleg, 8 J.) oder Nr. 5 (6 J.) für **Betriebsausgabenbelege der EÜR** gilt, ist uneinheitlich; für **Rechnungen** greift in jedem Fall § 14b UStG (8 J.).
- **Privatperson:** keine Kategorie, außer § 14b-Sonderfall und Verwendung (E13).

## 6. Offene Fragen an die Modellierung

1. **Frist am Typ oder an der Funktion?** Soll das Vokabular Fristen am Dokumenttyp führen (wie E6 vorsieht) oder eine zusätzliche Eigenschaft „Buchführungskategorie“ (Buch / Buchungsbeleg / Handelsbrief / sonstige) tragen, die je Verwendung gewählt wird? Ohne sie lässt sich Mahnung vs. Rechnung nicht trennen.
2. **Sammeltypen `statement` / `certificate`** zerlegen (Kontoauszug, Lohnabrechnung, Nebenkostenabrechnung, Zuwendungsbestätigung, Lohnsteuerbescheinigung) oder die Frist über die Bindung bestimmen?
3. **Zahlungsbeleg vs. Rechnung:** Kassenbon ≤ 250 € ist Rechnung (§ 33 UStDV), damit § 14b-Fall; trennt die Taxonomie Quittung und Kassenbon?
4. **Mahnung unter `invoice`:** Vererbt `skos:broader` eine Frist? Rechtlich falsch (6 vs. 8 Jahre).
5. **Fristregel „späteres Ende“:** E6 kennt Fristablauf und Bindung; die Ablaufhemmung (Festsetzungsfrist § 169 AO, Ende Betriebsprüfung/offene Veranlagung) ist ein dritter Mechanismus. Eigenes Startereignis „Ende der Festsetzungsfrist“?
6. **Startereignis-Vorrat (E25)** mindestens: Schluss des Kalenderjahres der letzten Eintragung · des Belegs/Rechnungsausstellung · des Empfangs/Absendens · der letzten Lohnzahlung · Bekanntgabe der Steuerfestsetzung · letzte Betriebsprüfung (§ 28p SGB IV, Folgejahr).
7. **Dauerverträge:** Startereignis „Vertragsschluss“ (Gesetzeswortlaut) oder „Vertragsende“ (Praxis)?
8. **EÜR und Nr. 4/5:** Welche Dauer für Betriebsausgabenbelege ohne Rechnung bei Selbstständigen ohne Bilanz? Erst nach Prüfung der GoBD-Rz. klärbar.
9. **Kleinunternehmer und § 14b UStG** (nicht geprüft) und **Bauleistungen/Grundstück bei Privaten** (Rechnung + Beleg 2 Jahre) als eigener Fall in der Verwendung.
10. **Empfehlung vs. Pflicht** als Unterscheidung am Frist-Objekt (nötig: Rechtsgrundlage vs. Begründung).
11. **Ausweis/Urkunde/Anleitung:** keine Aufbewahrungsfrist, aber Gültigkeit/Termin; Zuordnung zu Terminen (E22) statt Fristen?
12. **Institute (Banken, Versicherer):** 10 Jahre für Buchungsbelege (Art. 97 § 19a Abs. 3 EGAO, § 257 Abs. 4 Satz 2 HGB), aber außerhalb des Zielkreises; bewusst ausschließen?

## 7. Nicht geprüft / zu verifizieren, bevor Werte ins Vokabular gehen
- GoBD (BMF, aktuelle Fassung 2025) Randziffern zu Aufbewahrung, Fristbeginn, Dauerverträge, EÜR (503 beim Abruf).
- § 14b Abs. 1 Satz 5 UStG: exakter Wortlaut Satzzählung, Fristbeginn der Zweijahresfrist.
- § 170 AO (Beginn der Festsetzungsfrist, Anlaufhemmung).
- § 35a EStG Nachweise, § 33 UStDV Kleinbetragsrechnung.
- BGBl. 2024 I Nr. 323 (BEG IV) Datum und Zählung der Änderungsartikel.
- Sozialversicherung/Sonstiges außer § 28f SGB IV.
