# Konwerter danych XML/JSON/YAML

Projekt zaliczeniowy - Narzędzia w branży IT (Lab5 i 6)

## Opis

Program konwertuje dane między formatami: `.json`, `.xml`, `.yml` / `.yaml`.

## Sposób użycia

```
converter.exe pathFile1.x pathFile2.y
```

**Przykłady:**
```
converter.exe dane.json dane.xml
converter.exe config.yaml output.json
converter.exe plik.xml wynik.yml
```

## Wymagania

Python 3.11+ oraz biblioteki:
```
pip install pyyaml
pip install pyinstaller
```

Lub uruchom skrypt instalacyjny:
```powershell
.\installResources.ps1
```

## Budowanie .exe

```powershell
pyinstaller --onefile converter.py
```

Plik `converter.exe` pojawi się w katalogu `dist/`.

## Struktura projektu

```
projekt/
├── converter.py              # Główny skrypt konwertera
├── installResources.ps1      # Skrypt instalacyjny (Task0)
├── README.md
└── .github/
    └── workflows/
        └── build.yml         # GitHub Actions - automatyczne budowanie
```

## Branchy Git

| Branch | Zawartość |
|--------|-----------|
| `Task0` | Skrypt installResources.ps1 |
| `Task1` | Parsowanie argumentów |
| `Task2` | Wczytywanie JSON |
| `Task3` | Zapis JSON |
| `Task4` | Wczytywanie YAML |
| `Task5` | Zapis YAML |
| `Task6` | Wczytywanie XML |
| `Task7` | Zapis XML |
| `master` | Wersja finalna + GitHub Actions |

## GitHub Actions

Workflow `.github/workflows/build.yml` uruchamia się:
- **automatycznie** raz w tygodniu (poniedziałek, 10:00 UTC)
- **automatycznie** po każdym push na branch `master`
- **ręcznie** przez przycisk „Run workflow" w zakładce Actions na GitHubie

Zbudowany plik `converter.exe` jest dostępny w zakładce **Actions → Artifacts**.
