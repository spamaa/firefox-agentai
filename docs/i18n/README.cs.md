# Firefox AI Agent
### Analyzátor viditelné oblasti prohlížeče využívající umělou inteligenci

<p align="center">
  🌐 <strong>Jazyky</strong>
</p>

<p align="center">
  <a href="../../README.md">English</a> |
  <a href="README.ar.md">العربية</a> |
  <strong>Čeština</strong> |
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
  <a href="README.pl.md">Polski</a> |
  <a href="README.pt.md">Português</a> |
  <a href="README.ru.md">Русский</a> |
  <a href="README.sv.md">Svenska</a> |
  <a href="README.tr.md">Türkçe</a> |
  <a href="README.uk.md">Українська</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-TW.md">繁體中文</a>
</p>

---

Nenáročný agent umělé inteligence napsaný v jazyce Python, který pořizuje snímky viditelné oblasti prohlížeče Firefox a využívá možnosti analýzy obrazu poskytované společností OpenAI k analýze obsahu zobrazeného na obrazovce a poskytování odpovědí zohledňujících kontext.

Aplikace umožňuje uživatelům analyzovat viditelný obsah prohlížeče stisknutím nastavitelné klávesové zkratky. Její chování je řízeno pomocí přizpůsobitelného promptu (zadání pro model AI), což umožňuje její využití k různým účelům bez nutnosti úprav kódu aplikace.

Projekt je dostupný pod názvem **foxagent**.

---

## 1. Úvod

Firefox AI Agent je desktopová aplikace, která kombinuje funkci snímání obrazovky s analýzou obrazu pomocí umělé inteligence.

Aplikace nepracuje přímo s vnitřní strukturou webové stránky v prohlížeči. Místo toho pořídí snímek viditelného okna prohlížeče Firefox a odešle jej nastavitelnému klientovi pro analýzu obrazu.

Model AI analyzuje snímek obrazovky podle pokynů definovaných v souboru `config.json`.

Aplikace je analytickým nástrojem využívajícím umělou inteligenci, nikoli autonomním systémem pro automatizaci prohlížeče.

Samostatně neprochází webové stránky, nekliká na jednotlivé prvky, nevyplňuje formuláře ani neprovádí jiné operace v prohlížeči.

## 2. Funkce

- Pořizování snímků viditelné oblasti prohlížeče Firefox.
- Analýza snímků obrazovky pomocí možností analýzy obrazu poskytovaných společností OpenAI.
- Možnost přizpůsobení promptů AI bez nutnosti úprav kódu aplikace.
- Nastavitelná cesta pro ukládání snímků obrazovky.
- Nastavitelné klávesové zkratky.
- Tři implementace klienta pro analýzu obrazu: OpenAI, Mock a Manual.
- Možnost provádění více po sobě jdoucích analýz během jednoho spuštění aplikace.
- Ochrana proti souběžnému zpracování více požadavků na analýzu.
- Lokální ukládání snímků obrazovky.
- Modulární architektura založená na abstraktním rozhraní `VisionClient`.
- Jednotkové a integrační testy.

### Podporovaní klienti pro analýzu obrazu

| Klient | Popis |
|---|---|
| `openai` | Provádí skutečnou analýzu obrazu pomocí rozhraní API OpenAI. |
| `mock` | Simuluje odpovědi AI pro účely testování aplikace. |
| `manual` | Umožňuje rozšíření aplikace o vlastní implementaci analýzy definovanou uživatelem. |

## 3. Požadavky

### Podporované platformy

- Operační systém: Windows 10 / Windows 11.
- Prohlížeč: Mozilla Firefox.
- Python: verze 3.12 nebo novější.
- PowerShell: vyžadován pro instalaci a spuštění aplikace.

V současné době aplikace podporuje pouze operační systém Windows a prohlížeč Mozilla Firefox.

### Instalace Pythonu

1. Stáhněte si instalační program Pythonu z oficiálních webových stránek:

   https://www.python.org/downloads/windows/

2. Spusťte instalační program.
3. Zaškrtněte možnost přidání Pythonu do proměnné prostředí PATH.
4. Ujistěte se, že je nainstalován Python Launcher.
5. Ověřte správnost instalace v prostředí PowerShell:

```powershell
py --version
```

Příkaz by měl zobrazit verzi Pythonu 3.12 nebo novější.

## 4. Instalace

### 4.1. Klonování repozitáře

```powershell
git clone https://github.com/spamaa/firefox-agentai.git
cd firefox-agentai
```

### 4.2. Instalace závislostí

Aplikace používá globální instalaci Pythonu. Nevyžaduje virtuální prostředí.

Závislosti projektu jsou uvedeny v souboru `requirements.txt`.

Nainstalujte je pomocí následujícího příkazu:

```powershell
py -m pip install -r requirements.txt
```

Požadované balíčky Pythonu:

- `pywin32`
- `mss`
- `Pillow`
- `psutil`
- `pywinauto`
- `openai`

Pokud některá z požadovaných knihoven chybí, nainstalujte ji pomocí globálního správce balíčků Pythonu:

```powershell
py -m pip install package_name
```

**Důležité:** Výše uvedené příkazy instalují balíčky do globálního prostředí Pythonu, nikoli do virtuálního prostředí.

## 5. Konfigurace OpenAI

Abyste mohli používat klienta OpenAI pro analýzu obrazu, potřebujete klíč API OpenAI.

### 5.1. Získání klíče API

1. Otevřete platformu OpenAI API:

   https://platform.openai.com/

2. Přihlaste se ke svému účtu.
3. Přejděte do sekce API Keys (Klíče API).
4. Vytvořte nový klíč API.
5. Zkopírujte klíč a bezpečně jej uložte.

### 5.2. Konfigurace klíče API

Aplikace načítá klíč API z proměnné prostředí `OPENAI_API_KEY`.

Pro aktuální relaci prostředí PowerShell použijte následující příkaz:

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

Chcete-li proměnnou nastavit trvale pro svůj uživatelský účet systému Windows, použijte následující příkaz:

```powershell
setx OPENAI_API_KEY "your-api-key"
```

Po použití příkazu `setx` otevřete nové okno prostředí PowerShell.

**Bezpečnostní upozornění:**

- Nikdy nevkládejte svůj skutečný klíč API do souboru `config.json`.
- Nikdy nezahrnujte klíče API do commitů v repozitáři na GitHubu.
- Nikdy svůj klíč API veřejně nesdílejte.
- Neuvádějte skutečné klíče API na snímcích obrazovky ani v dokumentaci.

### 5.3. Účtování využití API a výběr modelu

Předplatné ChatGPT automaticky nezahrnuje používání rozhraní API OpenAI.

Přístup k API a související vyúčtování jsou spravovány odděleně od předplatného ChatGPT.

Používání API může vyžadovat správně nastavený fakturační účet a dostatek dostupných finančních prostředků.

Náklady na používání API závisí na vybraném modelu a počtu požadavků.

Proměnná prostředí `OPENAI_MODEL` určuje, který model se používá pro analýzu.

Například:

```powershell
$env:OPENAI_MODEL = "your-supported-model"
```

Použijte model podporující analýzu obrazu, který je kompatibilní s aplikací.

## 6. Konfigurace aplikace

Chování aplikace je řízeno prostřednictvím souboru `config.json`.

Konfigurační soubor umožňuje uživatelům měnit pokyny pro analýzu a nastavení aplikace bez nutnosti úprav zdrojového kódu.

### Konfigurační pole

| Pole | Popis |
|---|---|
| `prompt` | Pokyny určující, co má model AI provést s pořízeným snímkem obrazovky. |
| `viewport_path` | Cesta, do které se ukládá pořízený snímek obrazovky. Toto umístění lze změnit. |
| `vision_client` | Výběr klienta pro analýzu obrazu: `manual`, `mock` nebo `openai`. |
| `hotkey` | Nastavitelná klávesová zkratka používaná ke spuštění analýzy. |
| `exit_hotkey` | Nastavitelná klávesová zkratka používaná k ukončení aplikace z konzole. |

### Nastavitelné umístění snímků obrazovky

Nastavení `viewport_path` určuje, kam se ukládá pořízený snímek viditelné oblasti prohlížeče Firefox.

Například:

```json
"viewport_path": "captures/viewport.png"
```

Cestu lze změnit úpravou souboru `config.json` a zadáním jiného umístění souboru.

Uživatelé si tak mohou zvolit, kam se budou snímky obrazovky ukládat, aniž by museli upravovat zdrojový kód aplikace.

### Nastavitelné klávesové zkratky

Klávesové zkratky aplikace nejsou pevně zakódovány ve zdrojovém kódu. Obě zkratky lze změnit v souboru `config.json`.

- `hotkey` určuje klávesovou zkratku používanou ke spuštění analýzy viditelné oblasti prohlížeče.
- `exit_hotkey` určuje klávesovou zkratku používanou k ukončení aplikace.

Například:

```json
"hotkey": "ctrl+alt+f12",
"exit_hotkey": "ctrl+c"
```

Jedná se o hodnoty použité v ukázkové konfiguraci. Uživatelé je mohou nahradit jinými podporovanými kombinacemi kláves.

Nastavená klávesová zkratka pro ukončení aplikace funguje tehdy, když je aktivním oknem konzole PowerShell. Nenahrazuje standardní funkci kopírování pomocí kombinace Ctrl+C v prohlížeči Firefox.

### Nastavitelné prompty

Pole `prompt` je obzvláště důležité.

Definuje účel analýzy a určuje, jak má model AI interpretovat pořízený snímek.

Uživatelé mohou prompt přizpůsobit tak, aby aplikace mohla plnit různé úkoly.

Agenta lze například nakonfigurovat pro následující úlohy:

- Analýza technických otázek pokládaných při pracovních pohovorech.
- Odpovídání na otázky při pracovních pohovorech.
- Vysvětlování zdrojového kódu zobrazeného v prohlížeči.
- Analýza chyb překladače a diagnostických zpráv.
- Vytváření shrnutí článků.
- Překládání nebo vysvětlování viditelného obsahu.
- Analýza technické dokumentace.

Změna způsobu využití aplikace nevyžaduje žádné úpravy jejího zdrojového kódu.

### Příklad 1: Technický pracovní pohovor zaměřený na Embedded C

```json
{
    "prompt": "Analyzuj přiložený snímek obrazovky.\n\nObsahuje technickou otázku z pracovního pohovoru týkající se programování v jazyce C pro vestavěné systémy (Embedded C).\n\nPřečti si otázku a připrav stručnou odpověď v angličtině. Přečtení odpovědi by nemělo trvat déle než 2 minuty.\n\nOtázku nepřekládej. Odpověz přímo, jako při pracovním pohovoru.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

### Příklad 2: Obecné otázky z pracovního pohovoru s odpověďmi v češtině

```json
{
    "prompt": "Analyzuj přiložený snímek obrazovky.\n\nObsahuje otázku z pracovního pohovoru.\n\nPřečti si otázku a připrav stručnou odpověď v češtině. Přečtení odpovědi by nemělo trvat déle než 2 minuty.\n\nOtázku nepřekládej. Odpověz přímo, jako při pracovním pohovoru.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

Výše uvedené prompty jsou napsány v češtině, ale mohou obsahovat pokyny, aby model odpovídal v libovolném zadaném jazyce.

**Důležité:** Soubor `config.json` lze libovolně upravovat. Podle podmínek licence FoxAgent Shareware License se změny tohoto konfiguračního souboru nepovažují za úpravy zdrojového kódu.

## 7. Použití

### 7.1. Příprava prohlížeče Firefox

Ukázkové stránky HTML jsou dostupné v adresáři:

```text
sample_questions/
```

Jedním z příkladů je:

```text
sample_questions/embedded_c_test_02.html
```

Před zahájením analýzy se ujistěte, že:

1. Okno prohlížeče Firefox obsahuje právě jednu kartu – stránku, která má být analyzována.
2. Celé okno prohlížeče Firefox je viditelné na obrazovce.
3. Žádné jiné okno nezakrývá ani část okna prohlížeče Firefox.
4. Okno prohlížeče Firefox je aktivní a přijímá vstup z klávesnice.
5. Okno prohlížeče Firefox zůstává aktivní a přijímá vstup z klávesnice po celou dobu analýzy.

**Důležité:**

- Nastavenou klávesovou zkratku pro spuštění analýzy stiskněte v okamžiku, kdy je aktivní analyzované okno prohlížeče Firefox, nikoli konzole PowerShell.
- Během analýzy nepřepínejte do jiné aplikace ani jiného okna.
- Během pořizování snímku obrazovky okno prohlížeče Firefox neminimalizujte ani nezakrývejte.

Pokud je otevřeno více oken prohlížeče Firefox, před stisknutím klávesové zkratky pro spuštění analýzy aktivujte konkrétní okno obsahující stránku, kterou chcete analyzovat.

### 7.2. Spuštění aplikace

V kořenovém adresáři projektu spusťte následující příkaz:

```powershell
py .\src\main.py
```

Aplikace zobrazí v konzoli PowerShell informace o licenci a zprávy související se spuštěním aplikace.

### 7.3. Spuštění analýzy

Stiskněte klávesovou zkratku nastavenou v poli `hotkey` souboru `config.json`.

Ukázková konfigurace používá následující klávesovou zkratku:

```text
Ctrl + Alt + F12
```

Aplikace provede následující kroky:

1. Identifikuje aktivní okno prohlížeče Firefox.
2. Určí viditelnou oblast prohlížeče.
3. Pořídí snímek viditelné oblasti prohlížeče.
4. Uloží snímek obrazovky do umístění určeného parametrem `viewport_path`.
5. Odešle snímek obrazovky nastavenému klientovi pro analýzu obrazu.
6. Zobrazí výslednou odpověď v konzoli.

### 7.4. Provádění více analýz

Během jednoho spuštění aplikace můžete opakovaně stisknout nastavenou klávesovou zkratku pro analýzu a znovu analyzovat aktuálně viditelnou oblast prohlížeče Firefox.

Při každém požadavku je pořízen snímek aktuálně viditelné oblasti prohlížeče a odeslán nastavenému modelu AI.

Analýzy jsou prováděny postupně.

Aplikace nezpracovává více požadavků na analýzu současně.

Pokud předchozí analýza stále probíhá, další stisknutí klávesové zkratky pro spuštění analýzy bude ignorováno a zobrazí se následující zpráva:

```text
Analysis already running. Hotkey ignored.
```

Po dokončení předchozí analýzy lze klávesovou zkratku znovu použít.

### 7.5. Klávesové zkratky

Klávesové zkratky lze nastavit prostřednictvím souboru `config.json`.

| Konfigurační pole | Výchozí hodnota v příkladu | Akce |
|---|---|---|
| `hotkey` | `Ctrl+Alt+F12` | Spuštění nové analýzy viditelné oblasti prohlížeče. |
| `exit_hotkey` | `Ctrl+C` | Ukončení aplikace. |

Výše uvedené hodnoty jsou příklady z dodané konfigurace. Nejedná se o pevně nastavené klávesové zkratky aplikace.

**Důležité:** Nastavená klávesová zkratka pro ukončení aplikace funguje tehdy, když je aktivním oknem konzole PowerShell. V prohlížeči Firefox si kombinace Ctrl+C zachovává svou standardní funkci kopírování.

## 8. Ukázkové otázky

Adresář `sample_questions/` obsahuje ukázkové stránky HTML určené k demonstraci a testování možností aplikace.

Tyto stránky lze otevřít v prohlížeči Firefox a analyzovat pomocí nastaveného promptu AI.

Příklad:

```text
sample_questions/
    embedded_c_test_02.html
```

Příklady se neomezují pouze na oblast Embedded C. Analyzovat lze potenciálně jakýkoli obsah, který je možné přehledně a čitelně zobrazit ve viditelné oblasti prohlížeče Firefox.

## 9. Zpracování chyb a řešení problémů

Aplikace obsahuje mechanismy pro zpracování chyb vznikajících při běžném provozu.

Následující tabulka popisuje některé typické problémy.

| Problém | Možná příčina | Doporučené řešení |
|---|---|---|
| `OPENAI_API_KEY is not set` | Chybí proměnná prostředí obsahující klíč API. | Nastavte proměnnou `OPENAI_API_KEY` v prostředí PowerShell. |
| `401 Incorrect API key` | Neplatný, chybný nebo již expirovaný klíč API. | Vygenerujte nový klíč API a aktualizujte proměnnou prostředí. |
| Žádná odpověď na požadavek na analýzu | Problém s konfigurací nebo selhání komunikace s API. | Zkontrolujte proměnné prostředí, konfiguraci API a síťové připojení. |
| Okno prohlížeče Firefox nebylo nalezeno | Prohlížeč Firefox není spuštěn nebo jeho okno nelze rozpoznat. | Spusťte prohlížeč Firefox a zkuste to znovu. |
| Nelze určit viditelnou oblast prohlížeče | Nepodařilo se určit polohu a rozměry okna prohlížeče Firefox. | Zkontrolujte stav a viditelnost okna prohlížeče Firefox. |
| Neplatná konfigurace | Nesprávné nebo chybějící hodnoty v souboru `config.json`. | Zkontrolujte syntaxi JSON a konfigurační pole. |
| `Analysis already running. Hotkey ignored.` | Předchozí požadavek na analýzu ještě nebyl dokončen. | Počkejte na dokončení aktuální analýzy. |

Nikdy neuvádějte skutečné klíče API v diagnostických protokolech, na snímcích obrazovky ani ve veřejně sdílených hlášeních.

## 10. Architektura

Aplikace využívá modulární architekturu, ve které mají jednotlivé komponenty jasně oddělené odpovědnosti.

### Průběh zpracování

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
Výstup do konzole
```

### Odpovědnosti jednotlivých komponent

| Komponenta | Odpovědnost |
|---|---|
| `HotkeyListener` | Detekuje nastavené klávesové zkratky. |
| `FirefoxDetector` | Identifikuje okna prohlížeče Firefox. |
| `FirefoxViewport` | Určuje polohu a rozměry viditelné oblasti prohlížeče Firefox. |
| `ScreenCapture` | Pořizuje snímek určené oblasti obrazovky. |
| `VisionClient` | Definuje abstraktní rozhraní pro analýzu obrazu. |
| `ManualVisionClient` | Poskytuje implementaci ruční analýzy obrazu. |
| `MockVisionClient` | Simuluje odpovědi pro účely testování. |
| `OpenAIVisionClient` | Zajišťuje komunikaci s rozhraním API OpenAI. |

### Rozšiřitelnost

`VisionClient` je abstraktní rozhraní.

Tento návrh umožňuje přidávat další klienty pro analýzu obrazu nebo vlastní implementace analýzy bez nutnosti přepracování ostatních komponent aplikace.

## 11. Spouštění testů

Projekt obsahuje jednotkové testy jednotlivých komponent aplikace a integrační testy klienta OpenAI.

Testy se spouštějí pomocí globální instalace Pythonu.

Chcete-li spustit kompletní sadu testů, spusťte v kořenovém adresáři projektu následující příkaz:

```powershell
py -m unittest discover -s tests -v
```

Přepínač `-v` aktivuje podrobný výstup, který zobrazuje výsledky jednotlivých testů.

V globálním prostředí Pythonu musí být nainstalovány všechny požadované závislosti.

## 12. Omezení

Aplikace má několik důležitých provozních omezení.

### Analýza založená na snímcích obrazovky

Agent pořizuje snímek viditelného obsahu obrazovky namísto přímého získávání obsahu stránky z prohlížeče Firefox.

Agent neprovádí následující činnosti:

- Nečte zdrojový kód HTML stránky.
- Nepřistupuje k objektovému modelu dokumentu (DOM) v prohlížeči.
- Nezískává skryté prvky stránky.
- Automaticky neposouvá obsah stránky.
- Neanalyzuje obsah mimo zachycenou oblast prohlížeče.

### Požadavky na viditelnost okna

Celé okno prohlížeče Firefox obsahující analyzovanou stránku musí být viditelné.

Žádné jiné okno jej nesmí zakrývat, a to ani částečně.

Aplikace analyzuje zachycenou oblast obrazovky, nikoli izolovaný dokument prohlížeče.

### Čitelnost obrazu

Kvalita analýzy závisí na několika faktorech:

- Rozlišení obrazovky.
- Velikosti textu.
- Kvalitě obrazu.
- Viditelnosti obsahu.
- Kontrastu a čitelnosti.

Obsah, který je příliš malý, zakrytý nebo se nachází mimo viditelnou oblast prohlížeče, nemusí být správně interpretován.

### Omezení odpovědí generovaných umělou inteligencí

Odpovědi generované umělou inteligencí mohou obsahovat chyby nebo nepřesnosti.

Uživatelé by měli důležité technické informace nezávisle ověřovat a neměli by obsah generovaný umělou inteligencí považovat za zaručeně spolehlivý zdroj informací.

## 13. Ochrana soukromí a zabezpečení

### Ukládání snímků obrazovky

Aplikace ukládá pořízené snímky obrazovky lokálně.

Výchozí umístění je určeno v souboru `config.json`:

```json
"viewport_path": "captures/viewport.png"
```

Nastavení `viewport_path` lze změnit a určit tak jiné umístění pro ukládání snímků obrazovky.

Snímek obrazovky může obsahovat veškeré informace viditelné v oblasti prohlížeče Firefox.

Před zahájením analýzy by se uživatelé měli ujistit, že obrazovka neobsahuje citlivé nebo důvěrné informace.

### Přenos dat do rozhraní API OpenAI

Při použití klienta pro analýzu obrazu `openai` je pořízený snímek obrazovky odeslán k analýze do rozhraní API OpenAI.

To znamená, že informace viditelné na snímku obrazovky mohou být sdíleny s externí službou.

Před použitím aplikace ke zpracování důvěrných informací by se uživatelé měli seznámit s příslušnými zásadami používání dat a ochrany osobních údajů vztahujícími se na rozhraní API OpenAI.

### Zabezpečení klíče API

Klíč API OpenAI musí být uložen v proměnné prostředí.

Nikdy nezahrnujte klíče API do commitů v repozitáři ani je neuvádějte v konfiguračních souborech.

### Doporučené postupy pro správu obsahu repozitáře

Před zveřejněním repozitáře se ujistěte, že neobsahuje:

- Skutečné klíče API.
- Soukromé snímky obrazovky.
- Citlivé konfigurační údaje.
- Osobní nebo důvěrné informace.

Adresář `captures/` je určen k lokálnímu ukládání snímků obrazovky. Soukromé obrázky uložené v tomto adresáři by neměly být zahrnuty do commitů ve veřejném repozitáři.

## 14. Licence

Firefox AI Agent je distribuován za podmínek licence **FoxAgent Shareware License, Version 1.0**.

Program NENÍ freeware.

Právo na instalaci a používání Programu vyžaduje uhrazení jednorázového licenčního poplatku ve výši nejméně 1,00 USD za každého uživatele na každé pracovní stanici.

Každý jednotlivý uživatelský účet, pro který je Program nainstalován, vyžaduje uhrazení samostatného licenčního poplatku.

Každý fyzický počítač a každý virtuální počítač se považuje za samostatnou pracovní stanici.

Další šíření původní, nezměněné verze Programu je povoleno bez nutnosti úhrady poplatku nebo předchozího souhlasu Autora.

Úpravy zdrojového kódu vyžadují předchozí výslovný písemný souhlas Autora a uhrazení samostatně sjednaného licenčního poplatku.

Úpravy souboru `config.json` jsou výslovně povoleny bez nutnosti získání dalšího souhlasu nebo úhrady dalších poplatků.

Úplné licenční podmínky jsou k dispozici v souboru:

[LICENSE.md](../../LICENSE.md)

### Autor

**Grzegorz Dymek – GJP.data**

E-mail: g_dymek@o2.pl

PayPal: https://paypal.me/foxagentai

---

**Firefox AI Agent – Analyzátor viditelné oblasti prohlížeče využívající umělou inteligenci**

**FoxAgent Shareware License – Verze 1.0**