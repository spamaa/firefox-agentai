# Firefox AI Agent
### Analizator widocznego obszaru przeglądarki wykorzystujący sztuczną inteligencję

# Firefox AI Agent
### Analizator widocznego obszaru przeglądarki wykorzystujący sztuczną inteligencję

<p align="center">
  🌐 <strong>Języki</strong>
</p>

<p align="center">
  <a href="../../README.md">English</a> |
  <a href="README.ar.md">العربية</a> |
  <a href="README.cs.md">Čeština</a> |
  <a href="README.de.md">Deutsch</a> |
  <a href="README.es.md">Español</a> |
  <a href="README.fr.md">Français</a> |
  <a href="README.hi.md">हिन्दी</a> |
  <a href="README.id.md">Bahasa Indonesia</a> |
  <a href="README.it.md">Italiano</a> |
  <a href="README.ja.md">日本語</a>
  <br>
  <a href="README.ko.md">한국어</a> |
  <a href="README.nl.md">Nederlands</a> |
  <strong>Polski</strong> |
  <a href="README.pt.md">Português</a> |
  <a href="README.ru.md">Русский</a> |
  <a href="README.sv.md">Svenska</a> |
  <a href="README.tr.md">Türkçe</a> |
  <a href="README.uk.md">Українська</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-TW.md">繁體中文</a>
</p>

---

Lekki agent AI napisany w języku Python, który przechwytuje widoczny obszar przeglądarki Firefox i wykorzystuje możliwości analizy obrazu oferowane przez OpenAI do analizowania treści wyświetlanych na ekranie oraz udzielania odpowiedzi uwzględniających kontekst.

Aplikacja umożliwia użytkownikom analizowanie widocznej zawartości przeglądarki poprzez naciśnięcie konfigurowalnego skrótu klawiaturowego. Jej działanie jest kontrolowane za pomocą konfigurowalnego promptu (instrukcji dla modelu AI), dzięki czemu może być wykorzystywana do różnych celów bez konieczności modyfikowania kodu aplikacji.

Projekt jest dostępny pod nazwą **foxagent**.

---

## 1. Wprowadzenie

Firefox AI Agent jest aplikacją desktopową łączącą funkcję przechwytywania obrazu ekranu z analizą obrazu wykorzystującą sztuczną inteligencję.

Aplikacja nie wchodzi w bezpośrednią interakcję z wewnętrzną strukturą strony internetowej w przeglądarce. Zamiast tego przechwytuje obraz widocznego okna przeglądarki Firefox i przesyła uzyskany zrzut ekranu do konfigurowalnego klienta analizy obrazu.

Model AI analizuje zrzut ekranu zgodnie z instrukcjami zdefiniowanymi w pliku `config.json`.

Aplikacja jest narzędziem analitycznym wykorzystującym sztuczną inteligencję, a nie autonomicznym systemem automatyzacji przeglądarki.

Nie porusza się samodzielnie po stronach internetowych, nie klika elementów, nie wypełnia formularzy ani nie wykonuje innych operacji w przeglądarce.

## 2. Funkcjonalności

- Przechwytywanie widocznego obszaru przeglądarki Firefox.
- Analizowanie zrzutów ekranu z wykorzystaniem możliwości analizy obrazu oferowanych przez OpenAI.
- Konfigurowalne prompty AI bez konieczności modyfikowania kodu aplikacji.
- Konfigurowalna ścieżka zapisu zrzutów ekranu.
- Konfigurowalne skróty klawiaturowe.
- Trzy implementacje klienta analizy obrazu: OpenAI, Mock oraz Manual.
- Możliwość wykonywania wielu kolejnych analiz podczas jednej sesji aplikacji.
- Zabezpieczenie przed równoczesnym wykonywaniem wielu żądań analizy.
- Lokalne przechowywanie zrzutów ekranu.
- Modułowa architektura oparta na abstrakcyjnym interfejsie VisionClient.
- Testy jednostkowe i integracyjne.

### Obsługiwani klienci analizy obrazu

| Klient | Opis |
|---|---|
| `openai` | Wykonuje rzeczywistą analizę obrazu przy użyciu interfejsu API OpenAI. |
| `mock` | Symuluje odpowiedzi AI na potrzeby testowania aplikacji. |
| `manual` | Umożliwia rozszerzenie aplikacji o własną implementację analizy zdefiniowaną przez użytkownika. |

## 3. Wymagania

### Obsługiwane platformy

- System operacyjny: Windows 10 / Windows 11.
- Przeglądarka: Mozilla Firefox.
- Python: wersja 3.12 lub nowsza.
- PowerShell: wymagany do instalacji i uruchamiania aplikacji.

Obecnie aplikacja obsługuje wyłącznie system Windows oraz przeglądarkę Mozilla Firefox.

### Instalacja języka Python

1. Pobierz instalator języka Python z oficjalnej strony internetowej:

   https://www.python.org/downloads/windows/

2. Uruchom instalator.
3. Zaznacz opcję dodania języka Python do zmiennej PATH.
4. Upewnij się, że program Python Launcher został zainstalowany.
5. Zweryfikuj poprawność instalacji w środowisku PowerShell:

```powershell
py --version
```

Polecenie powinno wyświetlić informację o wersji Python 3.12 lub nowszej.

## 4. Instalacja

### 4.1. Klonowanie repozytorium

```powershell
git clone https://github.com/spamaa/firefox-agentai.git
cd firefox-agentai
```

### 4.2. Instalacja zależności

Aplikacja korzysta z globalnej instalacji języka Python. Nie wymaga środowiska wirtualnego.

Zależności projektu zostały wymienione w pliku `requirements.txt`.

Zainstaluj je za pomocą polecenia:

```powershell
py -m pip install -r requirements.txt
```

Wymagane pakiety języka Python:

- `pywin32`
- `mss`
- `Pillow`
- `psutil`
- `pywinauto`
- `openai`

Jeżeli brakuje którejś z wymaganych bibliotek, zainstaluj ją za pomocą globalnego menedżera pakietów języka Python:

```powershell
py -m pip install package_name
```

**Ważne:** Powyższe polecenia instalują pakiety w globalnym środowisku języka Python, a nie w środowisku wirtualnym.

## 5. Konfiguracja OpenAI

Aby korzystać z klienta analizy obrazu OpenAI, potrzebujesz klucza API OpenAI.

### 5.1. Uzyskanie klucza API

1. Otwórz platformę OpenAI API:

   https://platform.openai.com/

2. Zaloguj się na swoje konto.
3. Przejdź do sekcji API Keys (Klucze API).
4. Utwórz nowy klucz API.
5. Skopiuj klucz i przechowuj go w bezpiecznym miejscu.

### 5.2. Konfiguracja klucza API

Aplikacja odczytuje klucz API ze zmiennej środowiskowej `OPENAI_API_KEY`.

Aby ustawić zmienną dla bieżącej sesji PowerShell, wykonaj polecenie:

```powershell
$env:OPENAI_API_KEY = "twoj-klucz-api"
```

Aby trwale ustawić zmienną dla swojego konta użytkownika systemu Windows, wykonaj polecenie:

```powershell
setx OPENAI_API_KEY "twoj-klucz-api"
```

Po wykonaniu polecenia `setx` otwórz nowe okno PowerShell.

**Ostrzeżenie dotyczące bezpieczeństwa:**

- Nigdy nie umieszczaj rzeczywistego klucza API w pliku `config.json`.
- Nigdy nie zatwierdzaj kluczy API w repozytorium GitHub.
- Nigdy nie udostępniaj publicznie swojego klucza API.
- Nie umieszczaj rzeczywistych kluczy API na zrzutach ekranu ani w dokumentacji.

### 5.3. Rozliczenia API i wybór modelu

Subskrypcja ChatGPT nie obejmuje automatycznie korzystania z interfejsu API OpenAI.

Dostęp do API oraz związane z nim rozliczenia są zarządzane niezależnie od subskrypcji ChatGPT.

Korzystanie z API może wymagać odpowiednio skonfigurowanego konta rozliczeniowego oraz dostępnych środków.

Koszty korzystania z API zależą od wybranego modelu oraz liczby żądań.

Zmienna środowiskowa `OPENAI_MODEL` określa, który model jest wykorzystywany do analizy.

Przykład:

```powershell
$env:OPENAI_MODEL = "nazwa-obslugiwanego-modelu"
```

Użyj obsługiwanego przez aplikację modelu umożliwiającego analizę obrazu.

## 6. Konfiguracja aplikacji

Działanie aplikacji jest kontrolowane za pomocą pliku `config.json`.

Plik konfiguracyjny umożliwia użytkownikom zmianę instrukcji dotyczących analizy oraz ustawień aplikacji bez konieczności modyfikowania kodu źródłowego.

### Pola konfiguracyjne

| Pole | Opis |
|---|---|
| `prompt` | Instrukcje określające, co model AI powinien zrobić z przechwyconym zrzutem ekranu. |
| `viewport_path` | Ścieżka zapisu przechwyconego zrzutu ekranu. Lokalizację można zmienić. |
| `vision_client` | Wybór klienta analizy obrazu: `manual`, `mock` lub `openai`. |
| `hotkey` | Konfigurowalny skrót klawiaturowy służący do rozpoczęcia analizy. |
| `exit_hotkey` | Konfigurowalny skrót klawiaturowy służący do zakończenia działania aplikacji z poziomu konsoli. |

### Konfigurowalna lokalizacja zapisu zrzutów ekranu

Ustawienie `viewport_path` określa miejsce zapisu zrzutu widocznego obszaru przeglądarki Firefox.

Przykład:

```json
"viewport_path": "captures/viewport.png"
```

Ścieżkę można zmienić, wskazując inną lokalizację pliku poprzez edycję pliku `config.json`.

Pozwala to użytkownikom wybrać miejsce przechowywania zrzutów ekranu bez konieczności modyfikowania kodu źródłowego aplikacji.

### Konfigurowalne skróty klawiaturowe

Skróty klawiaturowe aplikacji nie są zapisane na stałe w kodzie źródłowym. Oba skróty można zmienić w pliku `config.json`.

- `hotkey` określa skrót klawiaturowy służący do rozpoczęcia analizy widocznego obszaru przeglądarki.
- `exit_hotkey` określa skrót klawiaturowy służący do zakończenia działania aplikacji.

Przykład:

```json
"hotkey": "ctrl+alt+f12",
"exit_hotkey": "ctrl+c"
```

Są to wartości używane w przykładowej konfiguracji. Użytkownicy mogą zastąpić je innymi obsługiwanymi kombinacjami klawiszy.

Skonfigurowany skrót zakończenia działania aplikacji działa wtedy, gdy aktywnym oknem jest konsola PowerShell. Nie zastępuje on standardowej funkcji kopiowania za pomocą Ctrl+C w przeglądarce Firefox.

### Konfigurowalne prompty

Pole `prompt` ma szczególne znaczenie.

Definiuje ono cel analizy i określa sposób, w jaki model AI powinien interpretować przechwycony obraz.

Użytkownicy mogą dostosować prompt do różnych zastosowań aplikacji.

Przykładowo agent może zostać skonfigurowany do:

- Analizowania pytań technicznych zadawanych podczas rozmów kwalifikacyjnych.
- Odpowiadania na pytania rekrutacyjne.
- Wyjaśniania kodu źródłowego wyświetlanego w przeglądarce.
- Analizowania błędów kompilatora i komunikatów diagnostycznych.
- Tworzenia streszczeń artykułów.
- Tłumaczenia lub wyjaśniania widocznych treści.
- Analizowania dokumentacji technicznej.

Zmiana sposobu wykorzystania aplikacji nie wymaga modyfikowania jej kodu źródłowego.

### Przykład 1: Techniczna rozmowa kwalifikacyjna z zakresu Embedded C

```json
{
    "prompt": "Przeanalizuj załączony zrzut ekranu.\n\nZawiera on pytanie techniczne z rozmowy kwalifikacyjnej dotyczące programowania w języku C dla systemów wbudowanych (Embedded C).\n\nPrzeczytaj pytanie i przygotuj zwięzłą odpowiedź w języku angielskim. Przeczytanie odpowiedzi nie powinno zająć więcej niż 2 minuty.\n\nNie tłumacz pytania. Udziel bezpośredniej odpowiedzi w stylu odpowiedzi udzielanej podczas rozmowy kwalifikacyjnej.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

### Przykład 2: Ogólne pytania rekrutacyjne z odpowiedziami w języku polskim

```json
{
    "prompt": "Przeanalizuj załączony zrzut ekranu.\n\nZawiera on pytanie z rozmowy kwalifikacyjnej.\n\nPrzeczytaj pytanie i przygotuj zwięzłą odpowiedź w języku polskim. Przeczytanie odpowiedzi nie powinno zająć więcej niż 2 minuty.\n\nNie tłumacz pytania. Udziel bezpośredniej odpowiedzi w stylu odpowiedzi udzielanej podczas rozmowy kwalifikacyjnej.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

Powyższe prompty zostały napisane w języku polskim, jednak mogą zawierać polecenie udzielania odpowiedzi przez model w dowolnym wskazanym języku.

**Ważne:** Plik `config.json` można swobodnie modyfikować. Zgodnie z warunkami licencji FoxAgent Shareware License zmiany w tym pliku konfiguracyjnym nie są uznawane za modyfikacje kodu źródłowego.

## 7. Użytkowanie

### 7.1. Przygotowanie przeglądarki Firefox

Przykładowe strony HTML znajdują się w katalogu:

```text
sample_questions/
```

Jednym z przykładów jest:

```text
sample_questions/embedded_c_test_02.html
```

Przed rozpoczęciem analizy upewnij się, że:

1. Okno przeglądarki Firefox zawiera dokładnie jedną kartę — stronę, która ma zostać przeanalizowana.
2. Całe okno przeglądarki Firefox jest widoczne na ekranie.
3. Żadne inne okno nie zasłania nawet części okna przeglądarki Firefox.
4. Okno przeglądarki Firefox jest aktywne i odbiera dane wejściowe z klawiatury.
5. Okno przeglądarki Firefox pozostaje aktywne przez cały czas trwania analizy.

**Ważne:**

- Naciśnij skonfigurowany skrót klawiaturowy uruchamiający analizę, gdy aktywne jest analizowane okno przeglądarki Firefox, a nie konsola PowerShell.
- Podczas analizy nie przełączaj się do innej aplikacji ani innego okna.
- Nie minimalizuj ani nie zasłaniaj okna przeglądarki Firefox podczas przechwytywania zrzutu ekranu.

Jeżeli otwartych jest kilka okien przeglądarki Firefox, przed naciśnięciem skrótu klawiaturowego uruchamiającego analizę aktywuj okno zawierające stronę, którą chcesz przeanalizować.

### 7.2. Uruchamianie aplikacji

W głównym katalogu projektu wykonaj polecenie:

```powershell
py .\src\main.py
```

Aplikacja wyświetli w konsoli PowerShell informacje dotyczące licencji oraz komunikaty związane z uruchamianiem programu.

### 7.3. Rozpoczynanie analizy

Naciśnij skrót klawiaturowy skonfigurowany w polu `hotkey` pliku `config.json`.

W przykładowej konfiguracji używany jest skrót:

```text
Ctrl + Alt + F12
```

Aplikacja wykona następujące czynności:

1. Zidentyfikuje aktywne okno przeglądarki Firefox.
2. Wyznaczy widoczny obszar przeglądarki.
3. Przechwyci obraz widocznego obszaru przeglądarki.
4. Zapisze zrzut ekranu w lokalizacji określonej przez `viewport_path`.
5. Prześle zrzut ekranu do skonfigurowanego klienta analizy obrazu.
6. Wyświetli uzyskaną odpowiedź w konsoli.

### 7.4. Wykonywanie wielu analiz

Podczas jednej sesji aplikacji możesz wielokrotnie naciskać skonfigurowany skrót klawiaturowy, aby ponownie przeanalizować aktualnie widoczny obszar przeglądarki Firefox.

Każde żądanie powoduje przechwycenie aktualnie widocznego obszaru przeglądarki i przesłanie go do skonfigurowanego modelu AI.

Analizy są wykonywane sekwencyjnie.

Aplikacja nie wykonuje wielu żądań analizy jednocześnie.

Jeżeli poprzednia analiza nadal trwa, kolejne naciśnięcie skrótu klawiaturowego uruchamiającego analizę zostanie zignorowane, a w konsoli zostanie wyświetlony następujący komunikat:

```text
Analysis already running. Hotkey ignored.
```

Po zakończeniu poprzedniej analizy skrót klawiaturowy może zostać użyty ponownie.

### 7.5. Skróty klawiaturowe

Skróty klawiaturowe można konfigurować za pomocą pliku `config.json`.

| Pole konfiguracyjne | Przykładowa wartość domyślna | Działanie |
|---|---|---|
| `hotkey` | `Ctrl+Alt+F12` | Rozpoczęcie nowej analizy widocznego obszaru przeglądarki. |
| `exit_hotkey` | `Ctrl+C` | Zakończenie działania aplikacji. |

Przedstawione powyżej wartości są przykładami pochodzącymi z dostarczonej konfiguracji. Nie są to skróty klawiaturowe przypisane na stałe w aplikacji.

**Ważne:** Skonfigurowany skrót zakończenia działania aplikacji działa wtedy, gdy aktywnym oknem jest konsola PowerShell. W przeglądarce Firefox kombinacja Ctrl+C zachowuje swoją standardową funkcję kopiowania.

## 8. Przykładowe pytania

Katalog `sample_questions/` zawiera przykładowe strony HTML przeznaczone do demonstrowania i testowania możliwości aplikacji.

Strony te można otworzyć w przeglądarce Firefox i przeanalizować przy użyciu skonfigurowanego promptu AI.

Przykład:

```text
sample_questions/
    embedded_c_test_02.html
```

Przykłady nie ograniczają się do zagadnień związanych z Embedded C. Potencjalnie można analizować dowolne treści, które mogą być czytelnie wyświetlone w widocznym obszarze przeglądarki Firefox.

## 9. Obsługa błędów i rozwiązywanie problemów

Aplikacja zawiera mechanizmy obsługi typowych problemów występujących podczas jej działania.

Poniższa tabela przedstawia niektóre często spotykane problemy.

| Problem | Możliwa przyczyna | Sugerowane rozwiązanie |
|---|---|---|
| `OPENAI_API_KEY is not set` | Brak zmiennej środowiskowej zawierającej klucz API. | Skonfiguruj zmienną `OPENAI_API_KEY` w środowisku PowerShell. |
| `401 Incorrect API key` | Nieprawidłowy, wygasły lub błędnie skopiowany klucz API. | Wygeneruj nowy klucz API i zaktualizuj zmienną środowiskową. |
| Brak odpowiedzi na żądanie analizy | Problem z konfiguracją lub błąd komunikacji z API. | Sprawdź zmienne środowiskowe, konfigurację API oraz połączenie sieciowe. |
| Nie znaleziono okna przeglądarki Firefox | Przeglądarka Firefox nie jest uruchomiona lub nie można wykryć jej okna. | Uruchom przeglądarkę Firefox i spróbuj ponownie. |
| Nie można wyznaczyć widocznego obszaru przeglądarki | Nie udało się określić położenia i wymiarów okna przeglądarki Firefox. | Sprawdź stan oraz widoczność okna przeglądarki Firefox. |
| Nieprawidłowa konfiguracja | Nieprawidłowe lub brakujące wartości w pliku `config.json`. | Sprawdź składnię JSON oraz pola konfiguracyjne. |
| `Analysis already running. Hotkey ignored.` | Poprzednie żądanie analizy nie zostało jeszcze zakończone. | Poczekaj na zakończenie bieżącej analizy. |

Nigdy nie umieszczaj rzeczywistych kluczy API w dziennikach diagnostycznych, na zrzutach ekranu ani w publicznie udostępnianych raportach.

## 10. Architektura

Aplikacja wykorzystuje architekturę modułową, w której poszczególne komponenty mają jasno określone i rozdzielone zakresy odpowiedzialności.

### Przebieg przetwarzania

```text
HotkeyListener
     |
     v
FirefoxDetector
     |
     v
FirefoxViewport
     |
     v
ScreenCapture
     |
     v
VisionClient
     |
     +---- ManualVisionClient
     |
     +---- MockVisionClient
     |
     +---- OpenAIVisionClient
     |
     v
Wyświetlenie wyniku w konsoli
```

### Zakres odpowiedzialności poszczególnych komponentów

| Komponent | Zakres odpowiedzialności |
|---|---|
| `HotkeyListener` | Wykrywa skonfigurowane skróty klawiaturowe. |
| `FirefoxDetector` | Identyfikuje okna przeglądarki Firefox. |
| `FirefoxViewport` | Określa położenie i wymiary widocznego obszaru przeglądarki Firefox. |
| `ScreenCapture` | Przechwytuje obraz określonego obszaru ekranu. |
| `VisionClient` | Definiuje abstrakcyjny interfejs służący do analizy obrazu. |
| `ManualVisionClient` | Udostępnia implementację ręcznej analizy obrazu. |
| `MockVisionClient` | Symuluje odpowiedzi na potrzeby testowania. |
| `OpenAIVisionClient` | Odpowiada za komunikację z interfejsem API OpenAI. |

### Możliwości rozbudowy

`VisionClient` jest interfejsem abstrakcyjnym.

Takie rozwiązanie umożliwia wprowadzanie dodatkowych klientów analizy obrazu lub własnych implementacji analizy bez konieczności przeprojektowywania pozostałych komponentów aplikacji.

## 11. Uruchamianie testów

Projekt zawiera testy jednostkowe poszczególnych komponentów aplikacji oraz testy integracyjne klienta OpenAI.

Testy są wykonywane z wykorzystaniem globalnej instalacji języka Python.

Aby uruchomić pełny zestaw testów, wykonaj w głównym katalogu projektu następujące polecenie:

```powershell
py -m unittest discover -s tests -v
```

Opcja `-v` włącza tryb szczegółowy, umożliwiający wyświetlanie wyników poszczególnych testów.

W globalnym środowisku języka Python muszą być zainstalowane wszystkie wymagane zależności.

## 12. Ograniczenia

Aplikacja ma kilka istotnych ograniczeń dotyczących jej działania.

### Analiza oparta na zrzutach ekranu

Agent przechwytuje widoczną zawartość ekranu, zamiast pobierać zawartość strony bezpośrednio z przeglądarki Firefox.

Agent nie wykonuje następujących czynności:

- Nie odczytuje kodu źródłowego HTML strony.
- Nie uzyskuje dostępu do modelu DOM przeglądarki.
- Nie pobiera ukrytych elementów strony.
- Nie przewija automatycznie zawartości strony.
- Nie analizuje treści znajdujących się poza przechwyconym obszarem przeglądarki.

### Wymagania dotyczące widoczności okna

Całe okno przeglądarki Firefox zawierające analizowaną stronę musi być widoczne.

Żadne inne okno nie może go zasłaniać, nawet częściowo.

Aplikacja analizuje przechwycony obszar ekranu, a nie wyodrębniony dokument przeglądarki.

### Czytelność obrazu

Jakość analizy zależy od kilku czynników:

- Rozdzielczości ekranu.
- Rozmiaru tekstu.
- Jakości obrazu.
- Widoczności treści.
- Kontrastu i czytelności.

Treści, które są zbyt małe, zasłonięte lub znajdują się poza widocznym obszarem przeglądarki, mogą nie zostać prawidłowo zinterpretowane.

### Ograniczenia odpowiedzi generowanych przez AI

Odpowiedzi generowane przez sztuczną inteligencję mogą zawierać błędy lub nieścisłości.

Użytkownicy powinni samodzielnie weryfikować istotne informacje techniczne i nie powinni traktować treści generowanych przez AI jako bezwzględnie wiarygodnego źródła informacji.

## 13. Prywatność i bezpieczeństwo

### Przechowywanie zrzutów ekranu

Aplikacja zapisuje przechwycone zrzuty ekranu lokalnie.

Domyślna lokalizacja jest określona w pliku `config.json`:

```json
"viewport_path": "captures/viewport.png"
```

Ustawienie `viewport_path` można zmienić, aby wskazać inną lokalizację zapisu zrzutów ekranu.

Zrzut ekranu może zawierać wszelkie informacje widoczne w obszarze przeglądarki Firefox.

Przed rozpoczęciem analizy użytkownicy powinni upewnić się, że ekran nie zawiera informacji wrażliwych ani poufnych.

### Przesyłanie danych do API OpenAI

Podczas korzystania z klienta analizy obrazu `openai` przechwycony zrzut ekranu jest przesyłany do interfejsu API OpenAI w celu przeprowadzenia analizy.

Oznacza to, że informacje widoczne na zrzucie ekranu mogą zostać udostępnione zewnętrznej usłudze.

Przed rozpoczęciem korzystania z aplikacji do przetwarzania informacji poufnych użytkownicy powinni zapoznać się z obowiązującymi zasadami wykorzystywania danych oraz polityką prywatności dotyczącą API OpenAI.

### Bezpieczeństwo klucza API

Klucz API OpenAI musi być przechowywany w zmiennej środowiskowej.

Nigdy nie zatwierdzaj kluczy API w repozytorium ani nie umieszczaj ich w plikach konfiguracyjnych.

### Dobre praktyki dotyczące zawartości repozytorium

Przed opublikowaniem repozytorium upewnij się, że nie zawiera ono:

- Rzeczywistych kluczy API.
- Prywatnych zrzutów ekranu.
- Wrażliwych danych konfiguracyjnych.
- Danych osobowych ani informacji poufnych.

Katalog `captures/` jest przeznaczony do lokalnego przechowywania zrzutów ekranu. Prywatne obrazy znajdujące się w tym katalogu nie powinny być uwzględniane w zmianach zatwierdzanych w publicznym repozytorium.

## 14. Licencja

Firefox AI Agent jest rozpowszechniany na warunkach licencji **FoxAgent Shareware License, Version 1.0**.

Program NIE jest oprogramowaniem typu freeware.

Prawo do instalacji i użytkowania Programu wymaga wniesienia jednorazowej opłaty licencyjnej w wysokości co najmniej 1,00 USD za każdego użytkownika na każdym stanowisku roboczym.

Każde indywidualne konto użytkownika, dla którego Program został zainstalowany, wymaga wniesienia odrębnej opłaty licencyjnej.

Każdy komputer fizyczny oraz każda maszyna wirtualna są uznawane za odrębne stanowisko robocze.

Dalsze rozpowszechnianie oryginalnej, niezmodyfikowanej wersji Programu jest dozwolone bez konieczności wnoszenia opłat ani uzyskiwania uprzedniej zgody Autora.

Modyfikowanie kodu źródłowego wymaga uzyskania uprzedniej, wyraźnej, pisemnej zgody Autora oraz wniesienia odrębnie uzgodnionej opłaty licencyjnej.

Modyfikowanie pliku `config.json` jest wyraźnie dozwolone bez konieczności uzyskiwania dodatkowej zgody ani wnoszenia dodatkowych opłat.

Pełne warunki licencji znajdują się w pliku:

[LICENSE.md](../../LICENSE.md)

### Autor

**Grzegorz Dymek – GJP.data**

E-mail: g_dymek@o2.pl

PayPal: https://paypal.me/foxagentai

---

**Firefox AI Agent – Analizator widocznego obszaru przeglądarki wykorzystujący sztuczną inteligencję**

**FoxAgent Shareware License – Wersja 1.0**