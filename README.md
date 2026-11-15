# myWatchList

myWatchList ist eine Watchlist-Anwendung für Aktien und ETFs, die Daten aus verschiedenen Quellen aggregiert, Werte nach benutzerdefinierten Scores rankt und exportierbare Reports generiert.

## Hauptfunktionen

- **Static Watch List**: Basisdaten inklusive Wertnamen, ISIN-Nummern, Branche, Sektor und Währung.
- **Analyst Data**: Expertenmeinungen, Kursziele und Bewertungen.
- **Derivatives Information**: Daten zu Optionen, Futures und strukturierten Produkten.
- **Fundamental Data**: Kernfinanzen und Unternehmenskennzahlen.
- **Performance Metrics**: Historische Renditen, Preisveränderungen und Volatilität.
- **Score Rankings**: Zentrale Rangliste basierend auf berechneten Score-Werten.
- **Reporting List**: Zusammengefasste Übersicht optimiert für Datenexport.

## Installation

```bash
pip install .
```

Oder mit Poetry:

```bash
poetry install
```

## Verwendung

```python
from mywatchlist import MyWatchListContainer

with MyWatchListContainer() as watch_list:
    watch_list.run_watchlist()
```

Oder direkt über den Entry Point:

```bash
python -m mywatchlist
```

## Konfiguration

Die Pfade können über Umgebungsvariablen konfiguriert werden:

| Variable | Standardwert | Beschreibung |
|---|---|---|
| `MYWATCHLIST_DATA_DIR` | `~/PycharmProjects/Data` | Verzeichnis für die Datenbankdateien |
| `MYWATCHLIST_SAFETY_COPY_DIR` | `~/Library/Mobile Documents/...` | Verzeichnis für Sicherheitskopien |

## Paketstruktur

```
mywatchlist/
├── __init__.py                      # Package-Exports
├── myWatchListContainer.py          # Haupt-Orchestrator
├── myRankingWatchList.py            # Ranking-Berechnung über SQL
├── myReportTopList.py               # Report-Generierung über SQL
├── myTableSQLRankingWatchList.py    # SQL-Tabellen-Logik für Ranking
└── myTableSQLReportTopList.py       # SQL-Tabellen-Logik für Reports
```

## Abhängigkeiten

Das Paket nutzt folgende externe Pakete:

- `yfinance` — Finanzdaten von Yahoo Finance
- `pandas` — Datenverarbeitung
- `mytuple`, `mydatabase`, `myfilebase`, `mysharesdefinition` — Hilfs- und Konfigurationspakete
- `mystaticwatchlist`, `myanalystwatchlist`, `myderivatewatchlist`, `myfundamentalswatchlist`, `myperformancewatchlist`, `mycalendarwatchlist` — WatchList-Submodule
- `mytimeseries`, `myyfinance`, `mysharesreport` — Zeitreihen, Finance-API und Report-Generierung

## Lizenz & Urheberrecht

© 2026, Brain Center Höfen. Alle Rechte vorbehalten.  
**Autor:** Oliver Rudow (oliver.rudow@googlemail.com)  
**Version:** 0.1.0
