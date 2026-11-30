# Review-Bericht R-9 (b) — BYWEEKNO an der Wochenjahresgrenze

Unabhängige Durchsicht des Entwurfs `docs/reports/r9b-weekno-week-year-boundary.md`
vor der menschlichen Freigabe. Ausgeführt mit `.venv/bin/python` (CPython 3.13.18,
`dateutil` 4.0.0, Editable-Install aus `src/dateutil`), Referenz
`tests/property/rrule_reference.py` (`expand`, `week_numbers`), Wochenzuordnung
gegen `date.isocalendar()` (stdlib).

## Reproducer

Der Entwurf enthält genau einen `python`-Codeblock (Zeilen 13–34) mit den Fällen
A, B und C; alle drei ausgeführt. `print(list(...))` gibt volle
`datetime(..., 9, 0)` aus; die Kommentare im Bericht nennen nur das Datum — konsistent
(alle Termine liegen auf 09:00 wie `dtstart`).

| Fall | ausgeführt | Ausgabe stimmt | Nachprüfung |
|---|---|---|---|
| A (`byweekno=[-52]`, MO, L18–20) | ja | **ja** — `2024-01-01, 2026-01-05, 2027-01-04` = Kommentar L21 | `isocalendar(2024-12-30) = (2025, 1)` = ISO 2025-W01 ✓; 2025 = 52 Wochen (Dec-28 → 2025-W52) ✓; `week_numbers(2024-12-30) = (1, -52)` ✓; Referenz `expand` = `2024-01-01, 2024-12-30, 2026-01-05, 2027-01-04` = Erwartung L46 ✓ |
| B (`byweekno=[52]`, SA, L24–26) | ja | **ja** — `1910-12-31, 1911-12-30, 1912-12-28, 1913-12-27` = Kommentar L27 | `isocalendar(1910-01-01) = (1909, 52)` = ISO 1909-W52 ✓; 1909 = 52 Wochen ✓; `week_numbers(1910-01-01) = (52, -1)` ✓; Referenz `expand` = obige Liste **plus** `1910-01-01` = Erwartung L46 ✓ |
| C (`byweekno=[53]`, SA, L30–32) | ja | **ja** — `1892-01-02, 1897-01-02, 1898-01-01` = Kommentar L33 | `isocalendar(1898-01-01) = (1897, 52)` = ISO 1897-W52 (nicht 53) ✓; 1897 = 52 Wochen ✓; die mitgeführten `1892-01-02` = ISO 1891-W53 und `1897-01-02` = ISO 1896-W53 sind echt Woche 53, Referenz stimmt hier überein ✓; Referenz `expand` = `1892-01-02, 1897-01-02` (ohne `1898-01-01`) = Erwartung L46–47 ✓ |

Die „Actual"-Listen stimmen in allen drei Fällen Zeichen für Zeichen mit den
Kommentaren (L21, L27, L33); die „Expected"-Mengen stimmen mit `expand`/`week_numbers`
und mit `isocalendar()` überein.

## Ursachen-Angaben (`dateutil/rrule.py` im Fork)

- `rrule.py:1195` → tatsächliche Zeile `if 1 in rr._byweekno:` — **stimmt**; die
  Logik L1195–1208 markiert die Tage am Jahresende, die zu Woche 1 des nächsten
  Wochenjahres gehören, nur wenn die Liste literal `1` enthält (Fall A).
- `rrule.py:1225` → tatsächliche Zeile `lnumweeks = 52+(self.yearlen-no1wkst) % 7//4`
  — **stimmt**; nutzt die Länge des laufenden Jahres (`self.yearlen`) mit Basis 52
  und liefert für die Jahre von B und C 53 statt 52.
- Mitgeführen Range `1162-1230`, `1179-1183`, `1195-1208`: alle korrekt (wnomask-Aufbau;
  Negativwerte über `numweeks` des Kalenderjahres, L1179–1183).

## Befunde

**F1 (mittel) — Auslegung als RFC-Wortlaut ausgegeben.** Fundstelle: Überschrift
„Expected (RFC 5545 3.3.10)" (L36) mit den unquotierten Sätzen L40–45 („Each week
belongs to exactly one week-year, and the FREQ period stays the calendar year, so
the days at the ends of a calendar year are candidates of that year with the number
of the week-year their week belongs to"). Laut Claim R-9 (Ruling Zyklus 236) und
M6-Review F2 ist genau dieser Schritt — Tage am Kalenderjahresrand seien Kandidaten
des Kalenderjahres, nummeriert nach ihrem eigenen Wochenjahr — eine **Auslegung** der
ISO-Delegation (l. 2333–2335) plus BYWEEKNO „Expand" (l. 2436), nicht Wortlaut; der
RFC verankert „Week number one of the calendar year" (l. 2336–2338) und sagt nie,
dass Wochenachbarn-Kandidaten der YEARLY-Periode sind. Die beiden wörtlichen Zitate
(L36–39) sind korrekt; problematisch ist, dass die Überschrift den ganzen Block als
RFC erscheinen lässt. Zusätzlich paraphrasiert L39–40 „week 1 of a year … in that
year" — der RFC sagt „of the **calendar** year"; gerade dieses Wort trägt die
Gegenlesart und sollte nicht fallen. Vorschlag: Zitate halten, den Kandidaten-/
Wochenjahr-Schritt ausdrücklich als Lesart kennzeichnen (z. B. „Reading BYWEEKNO by
each day's own week-year (ISO 8601, matches `date.isocalendar`), the days at a
calendar year's ends are candidates of the YEARLY period") und „calendar year" in der
Paraphrase beibehalten.

**F2 (niedrig) — falscher Klassenname.** Fundstelle: L50 „`_iteryearlybase.rebuild`
(`rrule.py:1162-1230`)". Im Fork existiert kein `_iteryearlybase`; der Code L1162–1230
liegt in `class _iterinfo` (`rrule.py:1127`), Methode `rebuild` (`rrule.py:1138`).
Die Zeilenbereiche stimmen, nur der Symbolname ist falsch. Vorschlag:
`_iteryearlybase.rebuild` → `_iterinfo.rebuild`.

**F3 (niedrig) — Base-Commit nicht nachvollziehbar.** Fundstelle: „Versions" L63–64,
base commit `b62bc18abf239505be27fcd874855bf089432483`. Offline (kein `.git`, kein
Netz) nicht prüfbar; `docs/claims.md` (R-9 (b)) notiert die Nachstellung aber auf
upstream master `261e291`, und die Berichte P-6/T-3 verwenden denselben Hash —
`b62bc18` ist ein Ausreißer. Python 3.13 passt zur Sandbox (3.13.18). Vorschlag:
den Hash auf den Commit setzen, auf dem der Fund tatsächlich nachgestellt wurde.

**F4 (niedrig) — Titel und Form.** Fundstelle: Titel L1 „BYWEEKNO 52 or 53" —
Fall A nutzt `-52`; ±52/±53 bzw. „negative values" wären konsistenter mit dem Text
(L6–7). Die dichten Absätze „Expected"/„Actual" stehen ohne `<details>`; AGENTS
empfiehlt für ausführlichen Hintergrund ein `<details>`-Tag — optional, nicht
blockierend, da der Bericht die Kurzfassung (L5–9) sauber voranstellt. Kein wörtliches
„always"/"proves" im Entwurf; die Überdehnung steckt allein in F1.

## Urteil

**einreichbar nach Änderungen** — alle Reproducer laufen und ihre Ist-/Soll-Ausgaben
stimmen exakt (inkl. `isocalendar`- und Referenz-Nachprüfung), aber F1 (Auslegung als
RFC-Wortlaut unter der Überschrift „Expected (RFC 5545 3.3.10)") und F2 (falscher
Klassenname `_iteryearlybase`) müssen vor dem Absenden korrigiert werden; F3/F4 sind
leicht.
