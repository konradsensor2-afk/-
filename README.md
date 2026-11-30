# SK NEXILIS | Ochrona + Awizacje

Repozytorium zawiera dwa programy desktopowe budowane jako aplikacje Windows **32-bit (x86)**.

## Struktura repozytorium

```text
SK-NEXILIS/
├── .github/
│   └── workflows/
│       └── build.yml          # automatyczne budowanie EXE w GitHub Actions
├── assets/                    # grafiki i zasoby wspólne
├── previews/                  # podglądy interfejsów
├── ui/                        # strony HTML aplikacji
├── Awizacje.py                # uruchamia moduł Awizacje
├── Ochrona.py                 # uruchamia moduł Ochrona
├── main.py                    # wspólny silnik aplikacji
├── requirements.txt           # zależności Pythona
├── .gitignore
└── README.md
```

## Wgrywanie do GitHub — ważne

1. Utwórz puste repozytorium na GitHub.
2. Rozpakuj ZIP na komputerze.
3. Otwórz rozpakowany folder projektu. **Zaznacz jego zawartość**, czyli `.github`, `assets`, `previews`, `ui` oraz pliki `.py`, `.md` i `.txt`.
4. Wgraj tę zawartość bezpośrednio do głównego katalogu repozytorium — nie twórz dodatkowego folderu wewnątrz repozytorium.
5. Upewnij się, że GitHub pokazuje na pierwszym poziomie foldery `.github`, `assets`, `previews`, `ui` oraz pliki `Ochrona.py`, `Awizacje.py`, `main.py`, `requirements.txt` i `README.md`.

> Jeśli GitHub nie pokazuje folderu `.github`, wgraj go osobno wraz z podfolderem `workflows` i plikiem `build.yml`. Bez tego automatyczne budowanie nie uruchomi się.

## Budowanie EXE

Workflow nazywa się **SK NEXILIS — Buduj EXE 32-bit**.

- Uruchamia się automatycznie po wypchnięciu zmian na `main` lub `master`.
- Można go też uruchomić ręcznie w zakładce **Actions** → **SK NEXILIS — Buduj EXE 32-bit** → **Run workflow**.
- Po udanym zakończeniu pobierz artefakt **SK-NEXILIS-EXE-32bit**.
- W ZIP-ie wynikowym znajdują się `Ochrona.exe`, `Awizacje.exe` i `README.txt`.

Build korzysta z Pythona 3.11 w architekturze x86. Workflow sprawdza obecność wymaganych plików i zatrzymuje się z czytelnym komunikatem, jeśli brakuje któregoś elementu.

## Zależności i uruchomienie

Zależności są zapisane w `requirements.txt`. Do uruchomienia skryptów źródłowych potrzebny jest Python oraz pakiety z tego pliku. Gotowe EXE są tworzone przez GitHub Actions.

## Gmail

Konfiguruj konto Gmail wyłącznie w aplikacji. Używaj hasła aplikacji Google, nie zwykłego hasła do konta. Nie umieszczaj haseł ani kluczy w repozytorium GitHub.

## Dane aplikacji

Dane użytkownika są przechowywane lokalnie w `%APPDATA%/SKnexilis/`.

## Status

Paczka zawiera kod źródłowy i konfigurację procesu budowania. Samo przygotowanie ZIP-a nie oznacza, że EXE zostały już skompilowane i przetestowane. Potwierdzeniem jest zielony przebieg GitHub Actions oraz test obu programów na komputerze Windows.

## Ważne: wymagania uruchomienia Windows

- Paczka jest budowana jako 32-bit (x86).
- Do uruchomienia interfejsu pywebview na Windows wymagany jest Microsoft Edge WebView2 Runtime. Jeśli komputer go nie ma, zainstaluj Evergreen WebView2 Runtime od Microsoft.
- GitHub Actions tworzy dwa foldery aplikacji (`Ochrona` i `Awizacje`) w ZIP-ie. Nie uruchamiaj samych plików EXE bez sąsiadujących plików z ich folderów.
- Program Ochrona synchronizuje Gmail co 120 sekund. Błąd chwilowego połączenia nie powinien zamykać okna; ręczna synchronizacja jest dostępna z przycisku.
- Dane i ustawienia są zapisywane lokalnie w `%APPDATA%\SKnexilis`.
