#!/bin/sh
# Rendert die Skizzen (Graphviz) und setzt skizze.html zusammen.
set -eu
cd "$(dirname "$0")"
for f in modell beispiel ablage; do
  dot -Tsvg "$f.dot" -o "$f.svg"
done
svg() { sed -n '/<svg/,$p' "$1.svg"; }
{
cat <<'EOF'
<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Skizze Zielmodell</title>
<style>body{font-family:sans-serif;max-width:1200px;margin:2em auto;line-height:1.45;color:#222}svg{max-width:100%;height:auto}h2{margin-top:2em}.k{display:inline-block;padding:0 .4em;border-radius:4px}li{margin:.2em 0}</style></head><body>
<h1>Skizze Zielmodell, Stand 2. Fassung</h1>
<p>Farben: <span class="k" style="background:#dce8f7">blau = Arten (SKOS) und Dokumente</span>
<span class="k" style="background:#dff3e6">grün = Dinge</span>
<span class="k" style="background:#fff6c8">gelb = Rechtsträger</span>
<span class="k" style="background:#ffe1cc">orange = Pflicht</span>
<span class="k" style="background:#d8f0d0">hellgrün = Anspruch</span>
<span class="k" style="background:#f3dcf3">lila = Gestaltungsfrist</span></p>

<h2>1. Drei Schichten</h2>
<p>Im öffentlichen Repo stehen die <b>Arten</b> (Schicht 1, SKOS) und die <b>Ontologie</b> (Schicht 2: welche
Dinge es gibt, welche Beziehungen erlaubt sind, geprüft per SHACL). Die echten Dinge (Schicht 3) legt nur der
Agent an; jedes verweist per „hat Art“ auf ein Konzept aus Schicht 1.</p>
EOF
svg modell
cat <<'EOF'
<h2>2. Beispiel: ein gemischt genutztes Auto einer Einzelunternehmerin</h2>
<p>Ein Rechtsträger, kein Ordner „Privat“ oder „Geschäft“. Dass das Auto zu 60 % betrieblich genutzt wird,
steht am Gegenstand (Facette Verwendung). Pflichten und Ansprüche haben eine Richtung: wer schuldet wem.</p>
EOF
svg beispiel
cat <<'EOF'
<h2>3. Ablagebaum (E14)</h2>
<p>Oben der Rechtsträger. Die Einzelunternehmerin hat keinen eigenen Stamm, die GmbH schon.</p>
EOF
svg ablage
cat <<'EOF'
<h2>4. Was sich gegenüber der ersten Fassung geändert hat</h2>
<ul>
<li><b>E14:</b> Rechtsträger statt Privat/Geschäft als oberste Ebene; Verwendung als Facette mit Anteil und Zeitraum.</li>
<li><b>Drei Schichten (Review K1):</b> Arten, Ontologie, Instanzen getrennt.</li>
<li><b>Ansprüche und Richtung (K2):</b> der alte Topf „Fristen und Pflichten“ ist geteilt in Leistung (Pflicht ↔ Anspruch, mit Schuldner und Gläubiger) und Gestaltungsfrist (Kündigung, Einspruch). Ausgangsrechnung und Erstattung sind jetzt abbildbar.</li>
<li><b>„Beleg für“ aufgeteilt (K3):</b> begründet, ändert, beendet, erfüllt, betrifft.</li>
<li><b>Aufbewahrung (K4):</b> am Dokument abgeleitet aus Dokumenttyp, Verwendung und Laufzeit des Dings, nicht nur aus dem Dokumenttyp.</li>
<li><b>Verhältnisarten (W2):</b> gegliedert nach Gegenstand, Rechtsgrund als Merkmal.</li>
<li><b>Gegenpartei (W3):</b> nur noch Akteurskategorien; Rollen wie „Vermieter“ folgen aus dem Verhältnis.</li>
<li><b>W4:</b> Zeitraum an Dokument, Verhältnis und Vorgang; Bezüge zwischen Dokumenten (ersetzt, Nachtrag zu, Antwort auf).</li>
<li><b>W6:</b> Akteursmerkmale (Gewerbe, umsatzsteuerpflichtig …) lösen Pflichten aus.</li>
<li>Ausweis als Gegenstandsart gestrichen.</li>
</ul>

<h2>5. Annahmen und offene Punkte</h2>
<ul>
<li>Pfadregel (E14): Rechtsträger / Bereich / Ding / Verhältnis am Ding / Jahr oder Monat. Der Bereich folgt aus der Art des Dings.</li>
<li>[Annahme] Gestaltungsfristen sind eine eigene Klasse, keine Pflicht.</li>
<li>Offen: Ablageort laufender Belege wie Tankbelege (am Ding oder als Belegstapel).</li>
<li>Offen: Korrektur der Entscheidung E6 (Aufbewahrung) und Gliederung der Verhältnisarten (W2) sind hier nur vorgeschlagen.</li>
<li>Offen: Zeitgliederung am Dokumenttyp oder am Bereich.</li>
<li>Vorbilder noch nicht geprüft: RiC-O, xdomea, MoReq2010, PIMO; Wiederverwendung von schema.org, DCTERMS, PROV-O, EN 16931.</li>
</ul>
</body></html>
EOF
} > skizze.html
