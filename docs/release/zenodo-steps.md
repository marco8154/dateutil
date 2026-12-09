# Zenodo: Release absichern-v1.0 archivieren

Schritte für die Visionärin / den Visionär (mit dem eigenen Konto). Jeder Schritt ist eine Handlung mit dem erwarteten Ergebnis. Zugangsdaten oder Tokens werden nicht verwendet.

## Was vorher erledigt sein muss

- M8 ist auf `master` gemergt (diese Release-Notizen und die Zenodo-Schritte inklusive).
- Das Einverständnis der Personen für die Credits wurde eingeholt, oder es wird bewusst ohne Namen gearbeitet (die Autorengruppe in `CITATION.cff` bleibt eine Gruppe ohne Einzelpersonen).
- Der Lead hat den Commit-Hash des `master`-Kopfs nach dem M8-Merge ermittelt und in seiner Nachricht benannt; hier steht der Platzhalter `<COMMIT>`.

## Schritte

1. Auf zenodo.org mit dem eigenen GitHub-Konto anmelden. Erwartetes Ergebnis: eingeloggtes Konto auf zenodo.org. (Bezeichnung kann abweichen)
2. Unter „GitHub“ (Kontomenü) das Repository `marco8154/dateutil` einschalten (Schalter „On“). Erwartetes Ergebnis: der Schalter steht auf „On“. Hinweis: nur Releases **nach** dem Einschalten werden archiviert. (Bezeichnung kann abweichen)
3. Tag-Namen prüfen: `absichern-v1.0` darf nicht mit upstream-Tags (z. B. `2.9.0`) kollidieren; `git tag -l 'absichern-*'` muss leer sein. Erwartetes Ergebnis: der Befehl gibt keine Ausgabe.
4. Commit wählen: der Kopf von `master`, nachdem M8 gemergt ist. Der Lead nennt den Hash in seiner Nachricht; hier steht der Platzhalter `<COMMIT>`. Erwartetes Ergebnis: ein Commit-Hash liegt vor.
5. Auf GitHub: Releases → „Draft a new release“ → Tag `absichern-v1.0` auf `<COMMIT>` anlegen, Titel `dateutil absichern v1.0`, Text aus `docs/release/notes-absichern-v1.0.md` einfügen, veröffentlichen. Erwartetes Ergebnis: das Release ist auf GitHub veröffentlicht und löst die Zenodo-Archivierung aus. (Bezeichnungen können abweichen)
6. Auf Zenodo die neue Aufzeichnung öffnen (einige Minuten Wartezeit), prüfen: Titel, Lizenz, Autorengruppe wie in `CITATION.cff`; Zenodo liest `CITATION.cff`, eine `.zenodo.json` gibt es bewusst nicht. Erwartetes Ergebnis: die Aufzeichnung passt zu `CITATION.cff`. (Bezeichnung kann abweichen)
7. Beide DOIs notieren (Concept-DOI für alle Versionen, Versions-DOI) und dem Lead per Nachricht schicken; der Lead trägt die Concept-DOI in `CITATION.cff` und `README.md` ein. Erwartetes Ergebnis: der Lead hat beide DOIs.

## Was dabei schiefgehen kann

- Repository nicht eingeschaltet → kein Archiv: Release löschen ist nicht nötig, einfach eine neue Version `absichern-v1.0.1` veröffentlichen.
- Falsche Metadaten → auf Zenodo „Edit“ und neu veröffentlichen, DOI bleibt.
