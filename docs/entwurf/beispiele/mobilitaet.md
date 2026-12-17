# Beispiel Mobilität: Fahrzeug, Kfz-Versicherung, Kfz-Steuer, Hauptuntersuchung

Abnahme für Issue #11. Die Daten in [`mobilitaet.ttl`](mobilitaet.ttl) sind erfunden;
`python3 tools/build.py` prüft die Datei zusammen mit den Vokabularen.

## Was die Datei enthält

| Art (Teil 1) | Klasse | Eigenschaften der Art |
|---|---|---|
| Fahrzeug | Gegenstandsart | eigener Ordner: ja · Bereich: Mobilität · benennt: Marke und Modell |
| Kfz-Versicherung | Verhältnisart | Rechtsgrund: Vertrag · eigener Ordner: ja · benennt: Versicherer |
| Kfz-Steuer | Verhältnisart | Rechtsgrund: Gesetz · eigener Ordner: ja · benennt: Kennzeichen |
| Hauptuntersuchung | Leistungsart | gilt für Fahrzeug · alle 2 Jahre ab der letzten Erfüllung |

Kfz-Versicherung und Kfz-Steuer stehen beide beim Fahrzeug und unterscheiden sich nur im
Rechtsgrund (E21).

## Abgeleitete Ordner (Dokument → Ort)

Der Ort entsteht aus dem Ding, an dem das Dokument liegt (`ont:attachedTo`), in der Reihenfolge
Rechtsträger › Bereich › Ding › Verhältnis (E14, E23). Der Stamm ist der Haushalt des Besitzers.

```
Haushalt (Erika Mustermann)
└── Mobilität                         (Bereich der Art „Fahrzeug“)
    └── Ford Fiesta                   (Marke und Modell)
        ├── Prüfbericht Hauptuntersuchung 2025-03-14      (liegt am Fahrzeug, kein Vertrag)
        ├── Kfz-Versicherung: Beispiel-Versicherung AG    (Police, Makler-Brief, Beitragsrechnung)
        └── Kfz-Steuer: AB-CD 123                          (Steuerbescheid)
```

- Der Makler-Brief liegt bei der Versicherung; Absender ist der Makler, Gegenpartei bleibt der
  Versicherer (E27).
- Die Hauptuntersuchung hängt an keinem Vertrag, deshalb liegt ihr Bericht am Fahrzeug (E9, E15).

## Abgeleitete Werte (werden nicht gespeichert)

- **Nächste Hauptuntersuchung:** letzte Erfüllung 2025-03-14 + 2 Jahre = 2027-03-14.
- **Aufbewahrung der Beitragsrechnung** (Beleg vom 2026-01-05): Kategorie Buchungsbeleg, 8 Jahre ab
  Ende des Kalenderjahres, also bis 2034-12-31. Sie gilt nur für den betrieblichen Anteil
  (15 %, „Keramikshop“); für den privaten Anteil greift die Pflicht meist nicht (E13, E29).
- **Prüferzugriff:** Alle Dokumente, deren Gegenstand oder Verhältnis eine Verwendung „betrieblich“
  trägt (hier das Fahrzeug), bilden die Sicht für die Prüferin; der Ordner bleibt unverändert (E14, A3, E24).
