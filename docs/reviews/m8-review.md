# M8-Review (scientific-review) — frische Augen

Review der Veröffentlichungsdateien gegen Register (`docs/claims.md`, `docs/limitations.md`) und die Lizenzentscheidung (`docs/decisions/0001-lizenz.md`). Keine der geprüften Dateien wurde geändert.

## Befunde

Keine Befunde (keine Zeile `F<n>`).

## Geprüft ohne Befund

**Prüfpunkt 1 — `README.md`, „What was shown“ vs. Register**

Jede Status-Zeile der Tabelle (`README.md:9–41`) stimmt mit der Spalte „Status“ von `docs/limitations.md:20–54` überein, und keine Aussage ist stärker als dort:

- P-1..P-5, P-7, P-8, Z-2, Z-3, R-2, R-3, R-5, R-6, D-1, D-2.1, D-3, D-4, D-5: „confirmed in the tested space“ / „bestätigt im getesteten Raum“ (z. B. `README.md:9` P-1 vs. `docs/limitations.md:22` P-1).
- P-6: „refuted“ / „widerlegt“ (`README.md:14` vs. `docs/limitations.md:27`).
- P-9: „known upstream; neither confirmed nor refuted in the register“ / „bekannt upstream … weder bestätigt noch widerlegt im Register“ (`README.md:17` vs. `docs/limitations.md:30`).
- Z-1: „refuted (for dst())“ / „widerlegt (für dst())“ (`README.md:18` vs. `docs/limitations.md:31`).
- T-1, T-2, T-3: „refuted“ / „widerlegt“ (`README.md:21–23` vs. `docs/limitations.md:34–36`).
- R-1: „confirmed (all expressible RFC examples)“ / „bestätigt“ (`README.md:24` vs. `docs/limitations.md:37`) — erschöpfend über alle 42 ausdrückbaren Beispiele, keine Stichprobe, daher nicht stärker.
- R-4: „confirmed … (naive dtstart only); refuted with zones; confirmed … for M6 extension“ / „bestätigt … nur für naiven dtstart; mit Zone widerlegt; Erweiterung M6 bestätigt …“ (`README.md:27` vs. `docs/limitations.md:40`).
- R-7, R-8, R-9 (b), R-10 (a): Teilwiderlegung mit Raum-Einschränkung, identisch (`README.md:30–31, 33–34` vs. `docs/limitations.md:43, 44, 46, 47`).
- R-10 (b): „refuted (expectation)“ / „widerlegt (Erwartung)“ (`README.md:35` vs. `docs/limitations.md:48`).
- D-2: „refuted“ / „widerlegt“ (`README.md:37` vs. `docs/limitations.md:50`).

**Prüfpunkt 2 — `README.md`, „Findings and upstream status“ vs. `docs/limitations.md` „Widerlegte Claims und Berichte“**

Alle Nummern stimmen überein (`README.md:68–79` vs. `docs/limitations.md:58–69`):

- P-6 → #1684 (`README.md:68`, `docs/limitations.md:58`)
- T-3 → #1683 (`README.md:69`, `docs/limitations.md:62`)
- R-4 → #348, #637 (`README.md:70`, `docs/limitations.md:63`)
- R-7 → #1588, #1589 (`README.md:71`, `docs/limitations.md:64`)
- R-8 → #1398, #1575 (`README.md:72`, `docs/limitations.md:65`)
- R-9 (b) → #1537 (`README.md:73`, `docs/limitations.md:66`)
- R-10 (a), R-10 (b) → #1425, #1573 (`README.md:74–75`, `docs/limitations.md:67–68`)
- D-2 → kein Bericht (`README.md:79`, `docs/limitations.md:69`)

**Prüfpunkt 3 — `README.md` „What was not shown“ deckt alle Grenzen ab**

„What was not shown“ (`README.md:47–62`) deckt jede Grenze aus „Allgemeine Grenzen“ (`docs/limitations.md:7–16`) und „Nicht untersucht“ (`docs/limitations.md:71–78`) ab: getestete Quelle `a78cbd8` (Z. 47 vs. `limitations.md:9`), nur getesteter Eingaberaum (Z. 48 vs. Z. 10), kein Beweis (Z. 49 vs. Z. 11), festes Hypothesis-Profil / 200 Beispiele (Z. 50 vs. Z. 12), lange Läufe als einzelne Seeds (Z. 51 vs. Z. 13), `tzdata` gepinnt 2026.6 für T-2, gleiche Datenquelle (Z. 52 vs. Z. 14), exakte Claims, keine Toleranz (Z. 53 vs. Z. 15), „Erwartung“ nicht dokumentiert (Z. 54 vs. Z. 16), BYSETPOS/BYWEEKNO/BYYEARDAY (Z. 55–57 vs. `limitations.md:73–75`), BYEASTER/HOURLY/MINUTELY/SECONDLY und Zonen bei R-7 (Z. 58 vs. Z. 76), kein Upstream-Bericht für D-2 und R-4 (Z. 59–60 vs. Z. 77–78).

**Prüfpunkt 4 — `CITATION.cff` und `docs/release/notes-absichern-v1.0.md`**

- Kein Personenname: `CITATION.cff:6` Autorengruppe „Contributors to the swarvex project dateutil absichern“; `notes-absichern-v1.0.md` nennt keine Einzelpersonen.
- Keine KI als Autor: keine KI in `authors` beider Dateien.
- Lizenz wie `docs/decisions/0001-lizenz.md`: `CITATION.cff:9–10` (Apache-2.0, BSD-3-Clause) und `notes-absichern-v1.0.md:19` („Apache-2.0 AND BSD-3-Clause“) entsprechen `0001-lizenz.md:9` („Apache-2.0 und BSD-3-Clause“).

**Prüfpunkt 5 — `docs/release/zenodo-steps.md` Schritte und notwendiger Schritt für DOI**

Jeder Schritt (Z. 13–19, Schritte 1–7) ist eine einzelne Handlung mit genanntem erwartetem Ergebnis. Der Schritt, ohne den kein DOI entsteht, ist vorhanden und enthalten: Schritt 5 (GitHub-Release veröffentlichen, löst die Zenodo-Archivierung und damit die DOI-Mintierung aus). Es fehlt kein solcher Schritt.

**Prüfpunkt 6 — `tools/credit_roles.py`: Autorenname ohne Einverständnis?**

Nein. `credit_table` baut die Zeilen nur aus `consent.items()` (`credit_roles.py:88–95`); Autornamen erscheinen nur, wenn sie in der Einverständnisdatei stehen. Weitere Autoren (`by_author` ohne `consent`, `credit_roles.py:102–112`) werden nur aggregiert als „N further contributors (named with their consent only)“ ausgehalten, ohne Einzelnamen. Ein Name kann daher nicht ohne Einverständnis in der Ausgabe erscheinen.
