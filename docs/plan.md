# Plan

Stand: 2026-12-03 (Lead-Zyklus 286). Zyklus 286: #954 angenommen (Abgabe 1328, Seed 2: 4 × 5000/0, Findings: none); #953 (Abgabe 1329, eigene Person) mit Review-Punkten im Peer-Review; neu #962 (Reproducer r10-gap-candidate ohne Projekt-Testcode). Zyklus 285: #951 (Abgabe 1326) angenommen, im Merge-Zug; danach werden #953–#955 frei. Zyklus 284: #951 (Abgabe 1324) zur Nacharbeit (Hauptteil gut, xfail-Test und Bericht zum Fund fehlen wieder). Zyklus 283: #951 (Abgabe 1322) erneut zur Nacharbeit (gap/fold wurden per `assume` verworfen statt verglichen, Spezifikation Punkt 4 missverständlich). Zyklus 282: #951 (Abgabe 1321) zur Nacharbeit (Fund echt, Ursache ist ein Lückenkandidat vor DTSTART, nicht UNTIL == DTSTART; Ausschluss zu breit). Zyklus 281: #950 angenommen (Abgabe 1320); Bericht R-10 (b) nachgeführt (Docstring, Duplikatsuche). Zyklus 280: #949 angenommen (Abgabe 1317), mit #952 im Merge-Zug; danach werden #950/#951 frei. Zyklus 279: #952 angenommen (Abgabe 1316, Lückenfall bestätigt, strict xfail + Bericht); #949 (Abgabe 1317) geprüft, Annahme nach der Pipeline-Prüfung; Duplikatsuche R-10 (b) ohne Treffer. Zyklus 278: M6 abgezeichnet (Nachricht 161), M7 freigegeben (Nachricht 157, A); Claim R-10 mit Ruling angelegt (`c881705`), #949–#955 geschnitten, Schätzung M7: 11. Zyklus 265: #879 gemergt (`b23a20e`), `docs/limitations.md` „Stand:“ nachgezogen; M6 wartet nur auf die Abzeichnung (Nachricht 161). Zyklus 262: #879 angenommen (Abgabe 1238), M6 33/33 fertig, Abzeichnung angefragt (Nachricht 161). Zyklus 261: Duplikatsuche R-9 (b) vom Lead (PR #1537 offen, behebt B/C; A dort als offen genannt), kein Bericht; #879 (limitations R-9 b) geschnitten, letzte M6-Aufgabe, Schätzung M6: 33. Zyklus 255: #868 (Abgabe 1227) und #871 (Abgabe 1228) angenommen; #870 (Abgabe 1229) geprüft, Annahme nach der Pipeline-Prüfung; #869 (Abgabe 1230, eigene Person) im Peer-Review. Zyklus 253: #853, #855, #858 (lange Läufe, alle 0 failing) und #860 (Gesamtreview M6, Abgabe 1217) angenommen; `docs/claims.md` R-4/R-9 nachgeführt (`5a38762`); aus dem Review #868–#871 geschnitten, Schätzung M6: 35. Zyklus 252: #852 angenommen (Abgabe 1209, Seed 1: 5000/0, Findings: none), im Merge-Zug; #853 (Abgabe 1210) noch in der Prüfung. Zyklus 251: #845/#847/#848/#850/#857 auf master; R-9 (b) mit BYMONTHDAY in `docs/claims.md` nachgeführt; neu #860 (Gesamtreview M6, nach #851), Schätzung M6: 30. Zyklus 250: #847/#848 angenommen. Zyklus 249: #857 per Peer-Review angenommen (Abgabe 1205), im Merge-Zug; #858/#859 folgen. Zyklus 248: #856 angenommen (Abgabe 1206), 5 Annahmen im Merge-Zug, 9 Aufgaben warten auf `depends_on`. Zyklus 247: #846 angenommen (Abgabe 1203), #847/#848/#851 werden nach dem Merge frei; Review #856 (Abgabe 1206) inhaltlich geprüft, Befunde F1–F4 vom Lead in den Berichtsentwurf R-9 (b) eingearbeitet, Annahme nach der Pipeline-Prüfung. Zyklus 246: #850 angenommen (Abgabe 1204), #852/#853 werden nach dem Merge frei; #846 (Abgabe 1203) geprüft, Annahme im nächsten Zyklus; #857 (Abgabe 1205, eigene Person) mit Review-Punkten in den Peer-Review. Zyklus 245: keine Abgaben zu prüfen; neu #857–#859 (R-4 Round-Trip mit BYYEARDAY/BYWEEKNO/BYSETPOS), Schätzung M6: 29. Zyklus 244: #849 angenommen (Abgabe 1201); #845 (Abgabe 1202, eigene Person) mit Review-Punkten in den Peer-Review; neu #856 (Review Berichtsentwurf R-9 b), Schätzung M6: 26. Zyklus 243: keine Abgaben; #850–#855 geschnitten (ankerfreie Orakel R-9 a/b, Einigkeit über leere Regeln, Review-Befund F5, mit langen Läufen), Schätzung M6: 25. Zyklus 242: Review #834 (Abgabe 1200) angenommen; #849 (limitations R-9 a) geschnitten, Zeile R-9 (b) bleibt eigene spätere Aufgabe; M7 zur Freigabe (Nachricht 157). Zyklus 241: #832/#833 angenommen (Abgaben 1198/1199), Review #834 (1200) geprüft, Annahme im nächsten Zyklus; aus dem Review #845–#848 geschnitten, Schätzung M6: 20. Zyklus 240: keine Abgaben, 5 Annahmen im Merge-Zug, Nachricht 156 offen. Zyklus 239: #819, #820, #821 (R-9 a vollständig), #830 und #831 angenommen (Abgaben 1184–1188), alle im Merge-Zug; #831 fand R-9-(b)-Fund an der Wochenjahresgrenze (Duplikatsuche: Nachricht 156). Zyklus 238: #829 angenommen (Abgabe 1181), im Merge-Zug. Zyklus 237: #818 angenommen (Abgabe 1182), im Merge-Zug; Abgabe 1181 (#829) inhaltlich in Ordnung, Annahme wartet auf die Pipeline-Prüfung. Zyklus 236: #816 angenommen (Abgabe 1178), im Merge-Zug; BYWEEKNO-Kette #829–#834 geschnitten (Lesart R-9 b als Ruling in `docs/claims.md`). Zyklus 235: Abgabe 1177 (#816) auf Nacharbeit (leere `bymonthday`-Liste bei YEARLY). Zyklus 234: M6 freigegeben (Nachricht 140, A), Claim R-9 angelegt (`6503a8f`), BYYEARDAY-Kette #816–#821 geschnitten, Schätzung M6: 16. Zyklus 219: Doppelabgabe 1123 zu #756 abgelehnt (Inhalt schon auf master), #756 geschlossen; M5-Schätzung 11, 100 %. Zyklus 218: #756 gemergt (`9e2facd`), M5 12/12; M6 wartet auf Nachricht 140. Zyklus 217: #756 angenommen (Abgabe 1121), im Merge-Zug; danach M5 12/12. Zyklus 214: #756 nicht gemergt (Merge-Zug), wieder in Arbeit; M5 erst danach fertig. Zyklus 212: R-8-Fund upstream bekannt (#1398, PR #1575), kein Fix-Task; M5 abgezeichnet; M6 wartet auf Nachricht 140. Zyklus 211: #756 angenommen (Abgabe 1097); M6 vorgeschlagen (Nachricht 140). Zyklus 210: #754/#755 angenommen (Abgaben 1094/1095), #756 folgt nach dem Merge. Zyklus 207: keine Abgaben, #751/#752 im Merge-Zug. Zyklus 206: #751 angenommen (Abgabe 1089), im Merge-Zug. Zyklus 205: Abgabe 1089 (#751) grün geprüft, Annahme vom System noch abgewiesen (Status `submitted`). Zyklus 204: #752 angenommen (Abgabe 1088); Abgabe 1089 (#751) noch in der Prüfung. Zyklus 202: #748 (Abgabe 1086) und #749 (Abgabe 1085, Review M5) angenommen; aus dem Review #751–#756 geschnitten, Schätzung M5: 14. Zyklus 200: #737 (Abgabe 1084) und #746 (Abgabe 1083, Peer-Review) angenommen, beide im Merge-Zug; #746 fand R-8-Fund WEEKLY erste Woche (Duplikatsuche: Nachricht 133). Zyklus 199: #736 angenommen (Abgabe 1082); #738–#741 durch #746–#749 ersetzt (leere BYSETPOS-Regeln getrennt geprüft, weil dateutil dann bis 9999 sucht). Zyklus 198: M5 freigegeben (Nachricht 129, Option A), Claim R-8 angelegt, #736–#741 geschnitten, Schätzung M5: 8. Zyklus 197: R-7-Fund upstream bekannt (#1588, PR #1589; Nachricht 123), kein Bericht. Zyklus 183: #706/#707 angenommen (Abgaben 1052/1053), M4 ohne offene Aufgabe; Abzeichnung M4 und Frage M5 per Nachricht 124. Zyklus 179: #704/#708 gemergt, #705 in Arbeit. Zyklus 177: #704 und #708 angenommen (im Merge-Zug); #705 folgt automatisch. Zyklus 176: #708 (`docs/limitations.md`) parallel zur Kette #704–#707 geschnitten. Zyklus 175: #667 angenommen (Review M4); daraus #704–#707. Zyklus 147: #659, #660, #662 angenommen (Abgaben 895, 896, 893), Merge-Zug ausstehend; danach werden #661, #663, #664 frei. Zyklus 145: Nachrichten 71/72/100 beantwortet bzw. eingearbeitet. R-1 neu geschnitten (#659/#660 Daten aus `docs/sources/rfc5545.txt`, #661 Golden-Test), Schätzung M3: 43 (+ eigenes R-1-Review). M4 geschnitten (#662–#667), Schätzung 7 (6 + Puffer). Zyklus 125: #425/#426 (lange Läufe P-3) angenommen (Abgaben 804/805), Merge-Zug ausstehend; damit ist M1/M2 ohne offene Aufgabe. Zyklus 124: #387 gemergt (`e44cedd`). Zyklus 121: #417/#418 (P-8) und #420 (P-4) nach Peer-Review gemergt; #387 (P-3) vom Peer-Review zurückgeschickt (alter, kaputter Test-Schritt, kein Pipeline-Beleg), wieder offen; #425/#426 folgen nach dem Merge von #387. Zyklus 88: #518 angenommen (Abgabe 654). Zyklus 83: #517 angenommen (Abgabe 647); #518/#519 werden nach dem Merge frei. Zyklus 79: #515 angenommen (Abgabe 642, Review M3); aus F1 neu #517 (R-2 count mit Zone, B) mit #518/#519 (lange Läufe), aus Fund 130 #520 (Marker R-4); F2–F5 vom Lead in `docs/claims.md`/D-2-Bericht korrigiert; Schätzung M3: 42. Zyklus 77: #511 angenommen (Abgabe 640), D-5 vollständig. Zyklus 76: M4 (Brute-Force-Referenz, Claim R-7) vorgeschlagen (Nachricht 72). Zyklus 74: #510 angenommen (Abgabe 638). Zyklus 72: #512 angenommen (Abgabe 636); nach dem Merge werden #513/#514 frei, #515 nach Merge von #509/#512. Zyklus 71: #476 durch #515 ersetzt (Review M3 ohne R-1, nach #509/#512). Zyklus 69: #499 angenommen (Abgabe 634), R-3 mit Zone vollständig. Zyklus 68: #498 angenommen (Abgabe 633); D-5/R-6 freigegeben (Nachricht 67), neu #509–#514 (#506–#508 ersetzt), Schätzung M3: 38. Zyklus 64: #489, #490 und #495 angenommen (Abgaben 621–623). Zyklus 62: #497 angenommen (Abgabe 618); #498/#499 folgen nach dem Merge automatisch. Zyklus 60: #491 angenommen (Abgabe 615). Zyklus 58: neu #497–#499 (R-3 mit Zone), Schätzung M3: 32; D-5/R-6 zur Freigabe (Nachricht 67). Zyklus 57: neu #493–#496 (R-2/R-5 und R-4 mit Zone), Schätzung M3: 29. Zyklus 50: #457 angenommen (Abgabe 573). Zyklus 49: neu #476 (Meilenstein-Review M3, nach #459–#464 und #475). Zyklus 48: #456 angenommen (Abgabe 571); neu #475 (Strategie: YEARLY/MONTHLY mit BYMONTHDAY/BYWEEKDAY, nach #456). Schätzung M3: 23. Zyklus 47: M3 geschnitten (#456–#474, Schätzung 22); #455 gemergt (`cb51322`). Zyklus 43: #452 angenommen (Abgabe 555); #454/#455 folgen nach dem Merge automatisch. Zyklus 42: #453 angenommen (Abgabe 556); Reproduktion aller Berichtsentwürfe auf upstream `a78cbd8`; Duplikatsuche angefragt (Nachricht 53). Zyklus 41: Neu #454/#455 (lange Läufe P-7 mit Rückgabeprüfung, nach #452). Schätzung M2: 36. Zyklus 40: #438 und #451 angenommen; aus dem Review neu #453 (M1, Form-Tupel) und #452 (M2, P-7-Rückgabe). Schätzung M1: 14, M2: 34. Zyklus 39: Neu #451 (Meilenstein-Review M1/M2, Stufe A, unabhängig von M3). Schätzung M2: 33. Zyklus 38: #439 angenommen (Abgabe 551, Z-1/Z-2 weit Seed 2), #438 weiter in Nacharbeit. Zyklus 34: #438/#439 in Nacharbeit (Test hatte `max_examples=120`, behoben `b00b68e`; Lauf ≈ 100 min). Zyklus 33: #423/#424 angenommen (Z-3 lange Läufe), #414 gemergt (`b845c37`). Zyklus 24: Neu: #417–#426 (lange Läufe P-3, P-4, P-8, Z-1/Z-2, Z-3; #425/#426 nach #387). Angenommen: #411, #412, #416; #414 in Nacharbeit. Schätzung M2: 30. M3-Interview angefragt (Nachricht 52). Zyklus 23: #415/#416 (lange Läufe P-2/P-5). Zusätzlich gemergt: #379, #381, #391, #394–#396, #397, #398, #399, #408. In Peer-Review: #387, #409, #410, #413. Zyklus 22: #410–#414 (aus Funden 99–101). Gemergt: #376–#378, #386, #388, #389, #390, #392, #393, #402, #404, #405, #406, #407. #408 angenommen (Abgabe 477), Merge-Zug ausstehend. In Peer-Review: #387 (Abgabe 443). Frei: #394–#397, #409 u. a. #391 wartet auf #381. Claims T-1 bis T-3 freigegeben (Nachricht 44), P-9 freigegeben (Nachricht 43). Schätzung M1: 13 Aufgaben.
Zyklus 171: #661, #665, #666 gemergt; R-1-Review erledigt (`docs/reviews/m3-r1-review.md`), M3 abgeschlossen (42/42); #663 neu abgegeben (1027), #667 folgt; Schätzung M4: 6. Zyklus 169: #664 gemergt (`1c872bd`); #665/#666 (lange Läufe R-7) angenommen (Abgaben 1005/1006), Merge-Zug ausstehend; #661/#663 weiter im Merge-Zug, #667 folgt nach #663.
Lead-Budget: 5 Mio. Tokens/Tag (nur Lead-Dienst).

## Meilenstein 1: Hypothesis-Grundgerüst (parser, tz)
Ziel: gemeinsame Strategien, mit denen jeder Claim als kleine B-Aufgabe testbar wird.

| # | Aufgabe | Level | Pfade | hängt ab von |
|---|---|---|---|---|
| L1 (keine Aufgabe) | Pipeline grün auf `master`: `.venv`, `TZ`, zwei `[tzpath]`-Tests abgewählt (Zyklus 3); Test-Schritt als `swarvex_tools/run_tests.sh` (Zyklus 5, `3c7bb15`) | D (Lead) | `swarvex.yaml`, `swarvex_tools/run_tests.sh` | – |
| #376 | `docs/claims.md`: erste Claims zu isoparse, parse, tz | D (Lead), Abnahme Visionär:in | `docs/claims.md` | Brief |
| #377 | Strategien Datum/Zeit/ISO-8601-Strings: `tests/property/strategies_iso.py` + Selbsttests | B | `tests/property/strategies_iso.py`, `tests/property/test_strategies_iso.py` | – |
| #378 | Strategien Zeitzonen (IANA-Schlüssel aus `zoneinfo.available_timezones()`, Instants um Übergänge): `tests/property/strategies_tz.py` + Selbsttests | B | `tests/property/strategies_tz.py`, `tests/property/test_strategies_tz.py` | – |
| #379 | Orakel `isoparse` ↔ `datetime.fromisoformat` | B | `tests/property/test_isoparse_oracle_prop.py` | #376, #377 |
| #381 (ersetzt #380) | Orakel `tz.gettz` ↔ `zoneinfo.ZoneInfo` (utcoffset, dst, fold); beide über Fixture `tz_source` aus derselben Quelle | B | `tests/property/test_tz_oracle_prop.py` | #376, #378 |
| #386 | P-8: `parse(dt.isoformat())` liefert `dt` | B | `tests/property/test_parser_roundtrip_prop.py`, `docs/reports/p8-*.md` | – |
| #387 | P-3: isoparse-Offsets → `tz.UTC` / `tzoffset` | B | `tests/property/test_isoparse_tz_prop.py`, `docs/reports/p3-*.md` | #377 |
| #388 | P-4: `24:00` → 00:00 des Folgetags | B | `tests/property/test_isoparse_prop.py` (anhängen), `docs/reports/p4-*.md` | #377 |
| #389 | Z-3: `datetime_exists`/`datetime_ambiguous`/`resolve_imaginary` gegen zoneinfo | B | `tests/property/test_tz_helpers_prop.py`, `docs/reports/z3-*.md` | #378 |
| #390 | Bekannte Fälle P-9 (Woche 53, upstream #1457 u. a.) und Docstring (#1629/#1630) als `xfail(strict=True)` | B | `tests/property/test_isoparse_week53_prop.py` | – |
| #391 | `strategies_tz.transitions`: Cache je Datenquelle (Fund 74) | B | `tests/property/strategies_tz.py`, `tests/property/test_strategies_tz.py` | #381, #389 |
| #413 | `wall_times_near_transitions`: Zone je Datenquelle (`ZoneInfo.no_cache`, Fund 101) | B | `tests/property/strategies_tz.py`, `tests/property/test_strategies_tz.py` | #391 |
| #414 | Z-1/Z-2-Orakel 1850–2100: Zeitraum-Parameter in den Strategien, neues Modul `test_tz_oracle_wide_prop.py` (Fund 99) | B | `tests/property/strategies_tz.py`, `tests/property/test_strategies_tz.py`, `tests/property/test_tz_oracle_wide_prop.py`, `docs/reports/z1w-*.md` | #413 |
| #453 | Form-Tupel `FULL_DATE_FORMS`/`WEEK_DATE_FORMS` aus `strategies_iso` exportieren, in zwei Tests importieren (Review M1/M2, F7) | B | `tests/property/strategies_iso.py`, `tests/property/test_isoparse_prop.py`, `tests/property/test_isoparse_week53_prop.py` | – |

(#382–#385 geschlossen: gleiche Aufgaben ohne Berichtspfad, ersetzt durch #386–#389.)

P-9 und der Docstring-Fall sind freigegeben und upstream bekannt (Nachricht 43): kein Bericht, nur bekannte Fälle (#390).

## Meilenstein 2: Fuzz-Ziele
Fuzz-Ziele (Hypothesis, keine nativen Fuzzer) für `parse` (wirft nur ParserError/OverflowError), `isoparse` und `tzstr`/`tzical`; lange Läufe als `simulation`-Aufgaben mit Zweitlauf. Schätzung: 20 Aufgaben (inkl. langer Läufe für T-1/T-3).

| # | Aufgabe | Level | Pfade | hängt ab von |
|---|---|---|---|---|
| #392 | Fuzz-Ziel P-6: `isoparse` wirft nur `ValueError`; bekannter Fund `OverflowError` bei Jahr 9999 (`9999-W53-1`, `9999-12-31T24:00`) als xfail + Berichtsentwurf | B | `tests/property/test_isoparse_fuzz_prop.py`, `docs/reports/p6-*.md` | – (nutzt `strategies_iso`, gemergt) |
| #393 | Fuzz-Ziel P-7: `parse` wirft nur `ParserError`/`OverflowError` | B | `tests/property/test_parser_fuzz_prop.py`, `docs/reports/p7-*.md` | – |
| #394 / #395 | Langer Lauf P-6, 200 000 Beispiele, Seed 1 / Seed 2 (Zweitlauf), Protokoll | A (`simulation`) | `docs/runs/p6-seed1.md` / `docs/runs/p6-seed2.md` | #392 |
| #396 / #397 | Langer Lauf P-7, 200 000 Beispiele, Seed 1 / Seed 2 (Zweitlauf), Protokoll | A (`simulation`) | `docs/runs/p7-seed1.md` / `docs/runs/p7-seed2.md` | #393 |
| #398 / #399 | Langer Lauf P-1 (upstream `test_timespec_auto`), 200 000 Beispiele, Seed 1 / Seed 2, Protokoll (lokal: 5000 Beispiele 9 s) | A (`simulation`) | `docs/runs/p1-seed1.md` / `docs/runs/p1-seed2.md` | – |
| #402 | Fuzz-Ziel T-1 `tzstr`; bekannter Fund `TypeError` für `UTC`/`GMT` als xfail + Bericht | B | `tests/property/test_tzstr_fuzz_prop.py`, `docs/reports/t1-*.md` | – |
| #405 (ersetzt #403) | Orakel T-2 `tzstr` (Fuß-Strings aus tzdata) ↔ zoneinfo; `<…>`-Ablehnung und Übergangszeiten als xfail + zwei Berichte | B | `tests/property/test_tzstr_oracle_prop.py`, `docs/reports/t2-*.md` | – |
| #404 | Fuzz-Ziel T-3 `tzical`; bekannter Fund `OverflowError` bei kaputtem `DTSTART` als xfail + Bericht | B | `tests/property/test_tzical_fuzz_prop.py`, `docs/reports/t3-*.md` | – |
| #406 / #407 | Langer Lauf T-1, 200 000 Beispiele, Seed 1 / Seed 2 (lokal: 5000 Beispiele 8 s) | A (`simulation`) | `docs/runs/t1-seed1.md` / `docs/runs/t1-seed2.md` | #402 |
| #408 / #409 | Langer Lauf T-3, 200 000 Beispiele, Seed 1 / Seed 2 (lokal: 5000 Beispiele 10 s) | A (`simulation`) | `docs/runs/t3-seed1.md` / `docs/runs/t3-seed2.md` | #404 |
| #410 | P-6-Fuzz-Ziel: `OverflowError`-Ausnahme von `startswith("9999")` auf `KNOWN_OVERFLOW` (Wochendatum nach 31.12.9999, Stunde 24 am letzten Tag) einschränken (Fund 100) | B | `tests/property/test_isoparse_fuzz_prop.py`, `docs/reports/p6-*.md` | – |
| #411 / #412 | Langer Lauf P-6 mit eingeschränkter Ausnahme, Seed 3 / Seed 4 | A (`simulation`) | `docs/runs/p6-seed3.md` / `docs/runs/p6-seed4.md` | #410 |
| #415 / #416 | Langer Lauf P-2/P-5 (`test_isoparse_oracle_prop.py`, beide Tests), 200 000 Beispiele, Seed 1 / Seed 2 (lokal: 5000 Beispiele je Test 20 s) | A (`simulation`) | `docs/runs/p2p5-seed1.md` / `docs/runs/p2p5-seed2.md` | – (#379 gemergt) |
| #417 / #418 | Langer Lauf P-8 (`test_parser_roundtrip_prop.py`), 200 000 Beispiele, Seed 1 / Seed 2 | A (`simulation`) | `docs/runs/p8-seed1.md` / `docs/runs/p8-seed2.md` | – |
| #419 / #420 | Langer Lauf P-4 (`test_midnight_24_is_next_day`), 200 000 Beispiele, Seed 1 / Seed 2 | A (`simulation`) | `docs/runs/p4-seed1.md` / `docs/runs/p4-seed2.md` | – |
| #421 / #422 | Langer Lauf Z-1/Z-2 (`test_tz_oracle_prop.py`), 20 000 Beispiele (lokal 2000 in 125 s), Seed 1 / Seed 2 | A (`simulation`) | `docs/runs/z1z2-seed1.md` / `docs/runs/z1z2-seed2.md` | – |
| #423 / #424 | Langer Lauf Z-3 (`test_tz_helpers_prop.py`), 20 000 Beispiele (lokal 2000 in 170 s), Seed 1 / Seed 2 | A (`simulation`) | `docs/runs/z3-seed1.md` / `docs/runs/z3-seed2.md` | – |
| #425 / #426 | Langer Lauf P-3 (`test_isoparse_tz_prop.py`), 200 000 Beispiele, Seed 1 / Seed 2 | A (`simulation`) | `docs/runs/p3-seed1.md` / `docs/runs/p3-seed2.md` | #387 |
| #451 | Meilenstein-Review M1/M2 (nur lesen), Bericht `docs/reviews/m1-m2-review.md` | A (`review`) | `docs/reviews/m1-m2-review.md` | – |
| #452 | P-7-Fuzz-Ziel: Rückgabe von `parse` ist ein `datetime` (Review M1/M2, F2) | B | `tests/property/test_parser_fuzz_prop.py`, `docs/reports/p7-*.md` | – |
| #454 / #455 | Langer Lauf P-7 mit Rückgabeprüfung (`test_parser_fuzz_prop.py`), 200 000 Beispiele, Seed 3 / Seed 4 | A (`simulation`) | `docs/runs/p7-seed3.md` / `docs/runs/p7-seed4.md` | #452 |

## Meilenstein 3: rrule und relativedelta
Freigegeben 2026-11-17 (Nachricht 52: Q1–Q4 ja, Claims R-1 bis R-5, D-1 bis D-3 abgezeichnet; D-4 über Q3). Schätzung 22 Aufgaben (19 geschnitten, Rest: Meilenstein-Review und Puffer). Jede Testdatei gehört genau einer Aufgabe; die langen Läufe folgen automatisch nach dem Merge ihres Tests.

| Aufgabe | Inhalt | Stufe | Pfade | Hängt ab von |
|---|---|---|---|---|
| #456 | Strategie `rrule_kwargs()` (endliche Regeln, verankerte `byxxx`-Filter, `until`-Fenster je Frequenz) | B | `tests/property/strategies_rrule.py`, `test_strategies_rrule.py` | – |
| #475 | Strategie erweitern: YEARLY×BYMONTHDAY, YEARLY×BYWEEKDAY, MONTHLY×BYWEEKDAY budgetiert; Worst-Case-Test | B | `tests/property/strategies_rrule.py`, `test_strategies_rrule.py` | #456 |
| #457 | Strategien für `relativedelta` (`base_datetimes`, `relative_time_kwargs`, `relative_kwargs`, `absolute_kwargs`) | B | `tests/property/strategies_relativedelta.py`, `test_strategies_relativedelta.py` | – |
| ~~#458~~ | RFC 5545 3.8.5.3: RRULE-Beispiele als JSON (`daten`, Rolle literature); geschlossen 2026-11-18 (keine Sandbox hat den RFC-Text, Fund 128), Neuschnitt nach `docs/sources/rfc5545.txt` (Nachricht 71) | A | `tests/property/data/rfc5545_rrule_examples.json` | – |
| ~~#459~~ | Golden-Test R-1; geschlossen mit #458, Neuschnitt danach | B | `tests/property/test_rrule_rfc_golden.py`, `docs/reports/r1-*.md` | #458 |
| #659 / #660 | R-1 Daten Teil 1 (Zeilen 6870–7118) / Teil 2 (7119–7351, Erratum 3883) als JSON, `id` = RRULE-Zeilennummer | A (`daten`) | `tests/property/data/rfc5545_rrule_examples_1.json` / `_2.json` | – |
| #661 | Golden-Test R-1 über beide Dateien | B | `tests/property/test_rrule_rfc_golden.py`, `docs/reports/r1-*.md` | #659, #660 |
| Lead | Review R-1 (`docs/reviews/m3-r1-review.md`): Stichprobe Daten gegen RFC, Golden-Test | D | `docs/reviews/m3-r1-review.md` | #661 |
| #460 | R-2 und R-5 | B | `tests/property/test_rrule_claims_prop.py`, `docs/reports/r2-*.md`, `r5-*.md` | #456 |
| #461 | R-3 (`count`, `before`, `after`, `between`, mit/ohne Cache) | B | `tests/property/test_rrule_query_prop.py`, `docs/reports/r3-*.md` | #456 |
| #477 | R-3 ergänzen: Abfragen auf vollständig gefülltem Cache (`_cache_complete`) | B | `tests/property/test_rrule_query_prop.py`, `docs/reports/r3-*.md` | #461 |
| #462 | R-4 (`rrulestr(str(r))`) | B | `tests/property/test_rrule_roundtrip_prop.py`, `docs/reports/r4-*.md` | #456 |
| #463 | D-1 und D-2 | B | `tests/property/test_relativedelta_prop.py`, `docs/reports/d1-*.md`, `d2-*.md` | #457 |
| #464 | D-3 und D-4 | B | `tests/property/test_relativedelta_fields_prop.py`, `docs/reports/d3-*.md`, `d4-*.md` | #457 |
| #465 / #466 | Lange Läufe R-2/R-5, 20 000 Beispiele, Seed 1 / 2 | A (`simulation`) | `docs/runs/r2r5-seed1.md` / `-seed2.md` | #460 |
| ~~#467 / #468~~ → #491 / #492 | Lange Läufe R-3, 20 000, Seed 1 / 2 (ersetzt, damit #477 mitläuft) | A | `docs/runs/r3-seed*.md` | #477 (gemergt) |
| #469 / #470 | Lange Läufe R-4, 20 000, Seed 1 / 2 | A | `docs/runs/r4-seed*.md` | #462 |
| #488 | D-2.1 (D-2 widerlegt): nur `years`/`months`, Hin- und Rückweg | B | `tests/property/test_relativedelta_prop.py`, `docs/reports/d2-1-*.md` | #463 |
| ~~#471 / #472~~ → #489 / #490 | Lange Läufe D-1/D-2.1, 200 000, Seed 1 / 2 (ersetzt, damit #488 mitläuft) | A | `docs/runs/d1d2-seed*.md` | #488 |
| #473 / #474 | Lange Läufe D-3/D-4, 200 000, Seed 1 / 2 | A | `docs/runs/d3d4-seed*.md` | #464 |
| #493 | R-2/R-5 mit zeitzonenbehaftetem `dtstart` (lokale Strategie `aware_rrule_kwargs`) | B | `tests/property/test_rrule_tz_claims_prop.py`, `docs/reports/r2-tz-*.md`, `r5-tz-*.md` | – |
| #494 | Fund R-4 mit Zone: `str(rrule)` verliert `tzinfo` (xfail + Bericht) | B | `tests/property/test_rrule_roundtrip_tz_prop.py`, `docs/reports/r4-rrule-str-drops-tzinfo.md` | – |
| #495 / #496 | Lange Läufe R-2/R-5 mit Zone, 20 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/r2r5tz-seed*.md` | #493 |
| #497 | R-3 mit zeitzonenbehaftetem `dtstart` (`count`, `before`, `after`, `between`; lokale Strategie) | B | `tests/property/test_rrule_query_tz_prop.py`, `docs/reports/r3-tz-*.md` | – |
| #498 / #499 | Lange Läufe R-3 mit Zone, 20 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/r3tz-seed*.md` | #497 |
| #509 | D-5: `dt2 + relativedelta(dt1, dt2) == dt1` (0001–9999, negative Sekundenbruchteile; upstream-PR #1676) | B | `tests/property/test_relativedelta_diff_prop.py`, `docs/reports/d5-*.md` | – |
| #510 / #511 | Lange Läufe D-5, 200 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/d5-seed*.md` | #509 |
| #512 | R-6: `rruleset` = sortierte Vereinigung aus Regeln und `rdate` minus `exdate` | B | `tests/property/test_rruleset_prop.py`, `docs/reports/r6-*.md` | – |
| #513 / #514 | Lange Läufe R-6, 20 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/r6-seed*.md` | #512 |
| vorgeschlagen (Nachricht 67) | D-5 `relativedelta(dt1, dt2)`, R-6 `rruleset`: je B + 2 lange Läufe, nach Freigabe | – | – | Freigabe |
| ~~#476~~ → #515 | Meilenstein-Review M3 ohne R-1 (Stufe A, `review`, nur lesen; inkl. D-5, R-6, Zonen-Varianten); R-1 bekommt nach dem Neuschnitt ein eigenes Review | A | `docs/reviews/m3-review.md` | #509, #512 |
| #517 | R-2 mit Zone: `count=n` liefert die ersten n Termine (Review M3, F1) | B | `tests/property/test_rrule_tz_claims_prop.py`, `docs/reports/r2-*.md` | – |
| #518 / #519 | Lange Läufe R-2 count mit Zone, 20 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/r2tzcount-seed*.md` | #517 |
| #520 | Marker `rrule`/`rrulestr` für R-4-Tests (Fund 130) | B | `tests/property/test_rrule_roundtrip*_prop.py` | – |

## Meilenstein 4: rrule gegen Brute-Force-Referenz
Freigegeben 2026-11-24 (Nachricht 72 Q2). Claim R-7. Referenz unabhängig von `rrule.py` (kein Import, kein Nachbau), Grundlage nur `docs/sources/`. BYSETPOS/BYWEEKNO später (`docs/out-of-scope.md`). Schätzung 10 (Zyklus 175).

| Aufgabe | Inhalt | Stufe | Pfade | Hängt ab von |
|---|---|---|---|---|
| #662 | Referenz `expand` (YEARLY–DAILY, BYMONTH/BYMONTHDAY/BYDAY mit Ordinal/BYHOUR/BYMINUTE/BYSECOND, WKST) + Selbsttests | C | `tests/property/rrule_reference.py`, `tests/property/test_rrule_reference.py` | – |
| #663 | Referenz gegen die R-1-Daten (eigener RRULE-Parser, ohne dateutil) | B | `tests/property/test_rrule_reference_rfc.py` | #662, #659, #660 |
| #664 | Orakeltest R-7: `list(rrule(**kw)) == expand(...)`, Fenster ≤ 731 Tage | B | `tests/property/test_rrule_reference_prop.py`, `docs/reports/r7-*.md` | #662 |
| #665 / #666 | Lange Läufe R-7, 20 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/r7-seed*.md` | #664 |
| #667 | Review M4 (Unabhängigkeit, RFC-Treue, Reichweite) | A (`review`) | `docs/reviews/m4-review.md` | #663, #664 |
| #704 | Referenz: Eingabeprüfung (Ordinal bei DAILY/WEEKLY, n=0, \|n\|>53), DTSTART-Kommentar, Selbsttests a–l (Review M4 F4–F6) | B | `tests/property/rrule_reference.py`, `tests/property/test_rrule_reference.py` | – |
| #705 | Erweiterter Orakeltest: mehrere Zeitwerte, Ordinalzahlen, `count`, YEARLY ohne BYMONTH, dtstart 1890–2210 (F1–F3, F7) | B | `tests/property/test_rrule_reference_wide_prop.py`, `tests/property/test_rrule_reference_prop.py` (nur Kommentar), `docs/reports/r7-wide-*.md` | #704 |
| #706 / #707 | Lange Läufe R-7 erweitert, 5 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/r7wide-seed*.md` | #705 |
| #708 | Grenzen der Ergebnisse je Claim (`publication`) | A (`text.de`) | `docs/limitations.md` | – |

#704–#707 aus Review M4 (Zyklus 175; ersetzen die ohne Meilenstein angelegten #700–#703). #708 (Zyklus 176) parallel, ohne Abhängigkeit. Schätzung M4: 11.

## Meilenstein 5: rrule BYSETPOS gegen Referenz
Freigegeben 2026-11-28 (Nachricht 129, Option A). Claim R-8. Vorgaben wie M4: Referenz unabhängig von `rrule.py`, nur `docs/sources/`; gemischte BYDAY-Listen ausgeschlossen (R-7, upstream #1588); BYWEEKNO/BYYEARDAY/BYEASTER/Zonen außerhalb; höchstens 2 offene Upstream-Berichte (#1683, #1684 offen), BYSETPOS-Fund upstream bekannt (#1398, PR #1575; Zyklus 212), kein Bericht, kein Fix-Task. **Abgezeichnet vom Lead, Zyklus 212:** alle Aufgaben angenommen, Review-Befunde F1–F6 eingearbeitet, Grenzen in `docs/limitations.md`. Lesart der Referenz: Ruling in `docs/claims.md` R-8. Schätzung 8 (6 + Puffer für Review-Befunde und `docs/limitations.md`).

| Aufgabe | Inhalt | Stufe | Pfade | Hängt ab von |
|---|---|---|---|---|
| #736 ✅ angenommen (Abgabe 1082) | Referenz: `bysetpos` in `expand`, Eingabeprüfung, Selbsttests a–l | C | `tests/property/rrule_reference.py`, `tests/property/test_rrule_reference.py` | – |
| #737 ✅ angenommen (Abgabe 1084) | Referenz gegen RFC-Beispiele L7259/L7267 | B | `tests/property/test_rrule_reference_rfc.py` | #736 |
| #746 (ersetzt #738) ✅ angenommen (Abgabe 1083), Fund `r8-weekly-first-week-setpos` | Orakeltest R-8 (`until` ≤ 731 Tage, leere Regeln nicht verglichen, 3 feste leere Fälle, Events empty/non-empty, 5 Pins) | B | `tests/property/test_rrule_reference_setpos_prop.py`, `docs/reports/r8-*.md` | #736 |
| #747 / #748 (ersetzen #739/#740) ✅ #747 gemergt, #748 angenommen (Abgabe 1086), beide ohne Fund | Lange Läufe R-8, 5 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/r8-seed*.md` | #746 |
| #749 (ersetzt #741) ✅ angenommen (Abgabe 1085), F1–F6 | Review M5 (inkl. Frage leere Regeln) | A (`review`) | `docs/reviews/m5-review.md` | #736, #737, #746 |
| #751 ✅ angenommen (Abgabe 1089) | Selbsttest COUNT schneidet innerhalb einer Periode (Review F3) | B | `tests/property/test_rrule_reference.py` | – |
| #752 ✅ angenommen (Abgabe 1088) | Fester leerer Fall DAILY (Review F5) | B | `tests/property/test_rrule_reference_setpos_prop.py` | – |
| #753 ✅ angenommen (Abgabe 1092) | Orakel R-8 mit COUNT (Review F4) | B | `tests/property/test_rrule_reference_setpos_prop.py`, `docs/reports/r8-count-*.md` | #752 |
| #754 / #755 ✅ angenommen (Abgaben 1094/1095), ohne Fund | Lange Läufe R-8 COUNT, 5 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/r8count-seed*.md` | #753 |
| #756 ✅ gemergt `9e2facd` (Abgabe 1121, nach Nacharbeit; 1097 nie gemergt; Doppelabgabe 1123 abgelehnt, Aufgabe danach geschlossen) | `docs/limitations.md` Zeile R-8 | A (`text.de`) | `docs/limitations.md` | #751–#755 |


## Meilenstein 6: rrule BYYEARDAY/BYWEEKNO gegen Referenz
**Abgezeichnet 2026-12-02 durch die Visionärin / den Visionär (Nachricht 161).** Freigegeben 2026-11-30 (Nachricht 140, Option A): BYYEARDAY zuerst, danach BYWEEKNO. Claim R-9 (a BYYEARDAY, b BYWEEKNO). Vorgaben wie M4/M5: Referenz unabhängig von `rrule.py`, Grundlage nur `docs/sources/` (RFC 5545 und Verified-Errata), naiv, keine gemischten BYDAY-Listen, Aufgaben ohne Netz und ohne Rückfragen, höchstens 2 offene Upstream-Berichte. Lesart BYYEARDAY: Ruling in `docs/claims.md` R-9. Schätzung 35 (Stand Zyklus 253; ursprünglich 16, a: 6 + `docs/limitations.md` + Puffer Review-Befunde; b: 6, #829–#834, Zyklus 236 mit `depends_on` geschnitten; #823–#828 wegen eines falschen Sollwerts geschlossen und ersetzt).

| Aufgabe | Inhalt | Stufe | Pfade | Hängt ab von |
|---|---|---|---|---|
| #816 | Referenz: `byyearday` in `expand`, Eingabeprüfung, Selbsttests a–m | C | `tests/property/rrule_reference.py`, `tests/property/test_rrule_reference.py` | – |
| #817 | Referenz gegen RFC-Beispiel L7148 (BYYEARDAY aus `OUT_OF_SCOPE_PARTS`) | B | `tests/property/test_rrule_reference_rfc.py` | #816 |
| #818 | Orakeltest R-9 (a): `until` ≤ 1461 Tage und COUNT-Variante, leere Regeln nicht verglichen, 3 feste leere Fälle, 5 Pins | B | `tests/property/test_rrule_reference_yearday_prop.py`, `docs/reports/r9-*.md` | #816 |
| #819 / #820 | Lange Läufe R-9 (a), 5 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/r9-seed*.md` | #818 |
| #821 | Review M6 (a) | A (`review`) | `docs/reviews/m6-yearday-review.md` | #816, #817, #818 |
| #849 ✅ angenommen (Abgabe 1201) | `docs/limitations.md` Zeile R-9 (a) BYYEARDAY, „Nicht untersucht“ ohne BYYEARDAY | A (`text.de`) | `docs/limitations.md` | – (#819–#821 fertig) |
| #879 ✅ gemergt (`b23a20e`) | `docs/limitations.md` Zeile R-9 (b), Fund R-9 (b) upstream bekannt (PR #1537), „Nicht untersucht“ | A (`text.de`) | `docs/limitations.md` | – |
| #829 | Referenz: `byweekno` in `expand`, `week_numbers`, Eingabeprüfung, Selbsttests a–m | C | `tests/property/rrule_reference.py`, `tests/property/test_rrule_reference.py` | #816 |
| #830 | Referenz gegen RFC-Beispiel L7179 (BYWEEKNO aus `OUT_OF_SCOPE_PARTS`) | B | `tests/property/test_rrule_reference_rfc.py` | #829, #817 |
| #831 | Orakeltest R-9 (b): `until` ≤ 1461 Tage und COUNT-Variante, BYDAY immer gesetzt, 3 feste leere Fälle, 6 Pins | B | `tests/property/test_rrule_reference_weekno_prop.py`, `docs/reports/r9b-*.md` | #829 |
| #832 / #833 | Lange Läufe R-9 (b), 5 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/r9b-seed*.md` | #831 |
| #834 ✅ angenommen (Abgabe 1200) | Review M6 (b) | A (`review`) | `docs/reviews/m6-weekno-review.md` | #829, #830, #831 |
| #845 ✅ gemergt | Referenz-Selbsttests BYWEEKNO: −53, ∩BYMONTHDAY, INTERVAL 2, Kommentar „1..7 January“ (Review M6 b, F3) | B | `tests/property/test_rrule_reference.py` | – |
| #846 ✅ angenommen (Abgabe 1203) | Orakel R-9 (b): `bymonthday` im Generator, Pin `first_week_monthday_1`, Grenzpins in `PINS`, leerer Fall `wkst`=SU, Docstring zu leeren Regeln (Review M6 b, F4–F6) | B | `tests/property/test_rrule_reference_weekno_prop.py`, `docs/reports/r9b-*.md` | – |
| #847 / #848 ✅ gemergt (Abgaben 1208/1207) | Lange Läufe R-9 (b) mit BYMONTHDAY, 5 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/r9b2-seed*.md` | #846 |
| #850 ✅ gemergt | Orakel R-9 (a) ohne Anker: Einigkeit über leere BYYEARDAY-Regeln (Horizont 30 × 366 Tage; Review M6 a, F5) | B | `tests/property/test_rrule_reference_yearday_empty_prop.py`, `docs/reports/r9-*.md` | – |
| #851 | Orakel R-9 (b) ohne Anker: Einigkeit über leere BYWEEKNO-Regeln, ±1..51 (Review M6 b, F4/F5) | B | `tests/property/test_rrule_reference_weekno_empty_prop.py`, `docs/reports/r9b-*.md` | #846 |
| #852 / #853 ✅ (Läufe 0 failing) | Lange Läufe #850, 5 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/r9e-seed*.md` | #850 |
| #854 / #855 ✅ (Läufe 0 failing) | Lange Läufe #851, 5 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/r9be-seed*.md` | #851 |
| #856 (angenommen, Abgabe 1206; F1–F4 eingearbeitet) | Review Berichtsentwurf R-9 (b): Reproducer ausführen, Zeilenangaben, Wortwahl, Form | A (`review`, `simulation`) | `docs/reviews/r9b-report-review.md` | – |
| #857 ✅ gemergt | R-4 Round-Trip `rrulestr(str(r))` mit BYYEARDAY/BYWEEKNO/BYSETPOS (until- und COUNT-Variante, 3 Pins) | B | `tests/property/test_rrule_roundtrip_yearday_prop.py`, `docs/reports/r4-*.md` | – |
| #858 / #859 ✅ (Läufe 0 failing) | Lange Läufe #857, 5 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/r4y-seed*.md` | #857 |
| #860 ✅ angenommen (Abgabe 1217) | Gesamtreview M6: R-9 (a)/(b) und R-4-Erweiterung als Ganzes (Behauptung gegen Test, Doppelungen, Namen, Unabhängigkeit, Pins, Kurzlauf) | A (`review`, `simulation`) | `docs/reviews/m6-milestone-review.md` | #851 |
| #868 | R-4 Round-Trip: Pins als `PINS` mit Meta-Tests, wirkungslosen BYWEEKNO-Pin trennen (Gesamtreview F11) | B | `tests/property/test_rrule_roundtrip_yearday_prop.py` | – |
| #869 | Orakel R-9 (a) ohne Anker: Meta-Tests für die drei Leere-Pins (F12) | B | `tests/property/test_rrule_reference_yearday_empty_prop.py` | – |
| #870 | Orakel R-9 (a): tote Behandlung ordinaler BYDAY entfernen, Docstring zu unerreichbaren Zweigen (F5, F8) | B | `tests/property/test_rrule_reference_yearday_prop.py` | – |
| #871 | `docs/limitations.md`: Zeile R-4 (Erweiterung M6) und R-9 (a) (leere Regeln, `too few`, Grenzen) (F1, F3, F4) | A (`text.de`) | `docs/limitations.md` | – |

## Meilenstein 7: rrule mit Zeitzonen gegen Referenz
Freigegeben 2026-12-02 (Nachricht 157, Option A). Claim R-10 (a Orakel gegen `expand_tz`, b Zeitpunkte streng aufsteigend). Vorgaben wie M4–M6: Referenz unabhängig von `rrule.py`, Grundlage nur `docs/sources/` und stdlib, Aufgaben ohne Netz und ohne Rückfragen, höchstens 2 offene Upstream-Berichte. Lesart der DTSTART-Zone (Erratum 4271: Lückentermine zählen, Offset vor der Lücke): Ruling in `docs/claims.md` R-10. Schätzung 11 (7 + `docs/limitations.md` + Puffer Review-Befunde).

| Aufgabe | Inhalt | Stufe | Pfade | Hängt ab von |
|---|---|---|---|---|
| #949 ✅ gemergt (`56543d2`) | Referenz: `expand_tz`, `wall_time_exists`, Selbsttests a–i | C | `tests/property/rrule_reference.py`, `tests/property/test_rrule_reference.py` | – |
| #950 ✅ angenommen (Abgabe 1320) | Referenz mit Zone gegen RFC-Beispiele (TZID America/New_York) | B | `tests/property/test_rrule_reference_tz_rfc.py` | #949 |
| #951 ✅ angenommen (Abgabe 1326) | Orakeltest R-10 (a): Wandzeit und UTC-Zeitpunkt, beide Zonenarten und Datenquellen, 5 Pins | B | `tests/property/test_rrule_reference_tz_prop.py`, `docs/reports/r10-*.md` | #949 |
| #952 ✅ gemergt (`633f19e`) | R-10 (b): Zeitpunkte streng aufsteigend; Lückenfall (Lead-Vorprüfung: doppelt) als strict xfail + Bericht | B | `tests/property/test_rrule_tz_instant_order_prop.py`, `docs/reports/r10b-*.md` | – |
| #953 (Abgabe 1329, Peer-Review) / #954 ✅ angenommen (Abgabe 1328) | Lange Läufe R-10 (a), 5 000, Seed 1 / 2 | A (`simulation`) | `docs/runs/r10-seed*.md` | #951 |
| #955 (in Arbeit) | Review M7 | A (`review`, `simulation`) | `docs/reviews/m7-review.md` | #949–#952 |
| #962 | Bericht r10-gap-candidate: Reproducer nur mit `datetime`/`zoneinfo`/`dateutil` (Regel A `byminute=[30]` → `[dtstart]`, Regel B `[15, 30]` → `[]`) | A (`simulation`) | `docs/reports/r10-gap-candidate-before-dtstart.md` | – |
| ✅ Zyklus 281 (Lead) | Berichtsentwurf R-10 (b) nachführen: Docstring `rrule` (`src/dateutil/rrule.py:332–339`) zitiert den Text vor Erratum 4271, Verhalten folgt dem Erratum; Duplikatsuche; upstream #275 | D (Lead) | `docs/reports/r10b-gap-instant-order.md` | #952 |
| später | `docs/limitations.md` Zeile R-10 | A (`text.de`) | `docs/limitations.md` | #953–#955 |

## Lead-Pflichten pro Fund (vor dem Einreichen)
1. Duplikatsuche upstream (Issues und PRs, alle Zustände, mehrere Formulierungen; Befehle in `AGENTS.md` oben), Ergebnis im Berichtsentwurf.
2. Reproduktion auf aktuellem upstream-master, Commit-Hash im Berichtsentwurf.
3. Abzeichnung durch die Visionärin / den Visionär; höchstens 2 offene Berichte.
