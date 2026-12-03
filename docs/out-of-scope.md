# Nicht im Umfang

Bewusst nicht gemacht, mit Grund, damit es niemand erneut vorschlägt. „Später“ heißt: kann als eigener Meilenstein wiederkommen, nur mit Freigabe der Visionärin / des Visionärs.

| Was | Status | Grund | Entschieden |
|---|---|---|---|
| R-7-Referenz mit `BYSETPOS` | jetzt M5 (Claim R-8) | war „später“ (Nachricht 72 Q2); freigegeben als M5 | Nachricht 129, 2026-11-28 |
| R-7-Referenz mit `BYWEEKNO` | später → M6 (Claim R-9 b, freigegeben Nachricht 140, 2026-11-30) | wie `BYSETPOS`: ISO-Wochenzählung mit `WKST` ist fehleranfällig in der Referenz | Nachricht 72 Q2, 2026-11-24 |
| R-7-Referenz mit `BYYEARDAY` (→ M6, Claim R-9 a, Nachricht 140), `BYEASTER`, HOURLY/MINUTELY/SECONDLY, Zeitzonen (→ M7, Claim R-10, Nachricht 157) | später | `rrule_kwargs()` erzeugt `BYYEARDAY`/`BYEASTER` nicht; M4 ist auf kleine naive Regeln DAILY bis YEARLY begrenzt (Ruling Zyklus 145) | Lead, 2026-11-24 |
| Upstream-Bericht D-2 (`(dt + rd) - rd`) | nicht | kein Fehler in dateutil, die Erwartung war zu weit (Nachricht 66) | Lead-Empfehlung, 2026-11-18 |
| Upstream-Bericht R-4 (`str(rrule)` verliert die Zone) | nicht | upstream bekannt: #348, #637, #806/#1631; ein Kommentar auf #637 nur auf ausdrückliche Anweisung | Nachricht 72 Q1, 2026-11-24 |
| Upstream-Bericht R-7 (gemischte `BYDAY`-Liste liefert Schnittmenge) | nicht | upstream bekannt: #1588 (offen), PR #1589 (offen), PR #1610 (geschlossen); strict-xfail meldet einen Merge von #1589 als XPASS | Nachricht 123, 2026-11-28 |
| Upstream-Bericht R-8 (WEEKLY + BYSETPOS, erste Woche ab `dtstart`) | nicht | upstream bekannt: #1398 (offen), PR #1575; strict-xfail meldet einen Merge als XPASS; kein Fix-Task (offener PR, `AGENTS.md`) | Lead, Zyklus 212, 2026-11-28 |
| Aufräumen der M6-Tests (Gesamtreview M6 F6, F7, F9, F10: abgeschriebene Hilfen, Namensdrift, Dateiname Round-Trip) | nicht | verhaltensneutral, kein Claim gewinnt dadurch; neue M7-Tests sollen Hilfen nicht weiter vervielfachen (Review M7, Prüffrage 6) | Lead, Zyklus 278, 2026-12-02 |
| Doppelte Hilfen in den M7-Tests (Review M7 F6: `_with_extras`, `_ordinal_terms`, `_rrule_parts`, Zonenlisten) | nicht | verhaltensneutral, kein Claim gewinnt dadurch; gleiche Begründung wie M6 | Lead, Zyklus 288, 2026-12-03 |
| Kommentar zu Fall [-52] an upstream PR #1537 (R-9 b) | nicht vorerst | Entscheidung der Visionärin / des Visionärs | Nachricht 161, 2026-12-02 |
