# Firefox AI Agent
### AI-baserat analysverktyg för webbläsarens synliga område

<p align="center">
  🌐 <strong>Språk</strong>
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
  <a href="README.pl.md">Polski</a> |
  <a href="README.pt.md">Português</a> |
  <a href="README.ru.md">Русский</a> |
  <strong>Svenska</strong> |
  <a href="README.tr.md">Türkçe</a> |
  <a href="README.uk.md">Українська</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-TW.md">繁體中文</a>
</p>

---

En lättviktig, Python-baserad AI-agent som tar en skärmbild av det synliga området (viewport) i webbläsaren Firefox och använder OpenAI:s bildanalysfunktioner för att analysera innehållet på skärmen och ge kontextanpassade svar.

Programmet gör det möjligt för användare att analysera synligt innehåll i webbläsaren genom att trycka på ett konfigurerbart kortkommando. Programmets beteende styrs av en anpassningsbar prompt, vilket gör att det kan användas för olika ändamål utan att programkoden behöver ändras.

Projektet är tillgängligt under namnet **foxagent**.

---

## 1. Introduktion

Firefox AI Agent är ett skrivbordsprogram som kombinerar skärmbildsfunktioner med AI-baserad bildanalys.

Programmet interagerar inte direkt med webbsidans interna struktur i webbläsaren. I stället tar det en skärmbild av det synliga Firefox-fönstret och skickar den till en konfigurerbar bildanalysklient.

AI-modellen analyserar skärmbilden enligt instruktionerna som definieras i `config.json`.

Programmet är ett AI-baserat analysverktyg och inte ett autonomt system för webbläsarautomatisering.

Det navigerar inte självständigt på webbplatser, klickar inte på element, fyller inte i formulär och utför inga åtgärder i webbläsaren.

## 2. Funktioner

- Ta skärmbilder av det synliga området i webbläsaren Firefox.
- Analysera skärmbilder med hjälp av OpenAI:s bildanalysfunktioner.
- Konfigurerbara AI-prompter utan ändringar i programkoden.
- Konfigurerbar sökväg för lagring av skärmbilder.
- Konfigurerbara kortkommandon.
- Tre implementationer av bildanalysklienten: OpenAI, Mock och Manual.
- Flera sekventiella analyser under en och samma programsession.
- Skydd mot samtidig körning av flera analysförfrågningar.
- Lokal lagring av skärmbilder.
- Modulär arkitektur baserad på ett abstrakt VisionClient-gränssnitt.
- Enhetstester och integrationstester.

### Bildanalysklienter som stöds

| Klient | Beskrivning |
|---|---|
| `openai` | Utför faktisk bildanalys med hjälp av OpenAI:s API. |
| `mock` | Simulerar AI-svar för testning av programmet. |
| `manual` | Tillhandahåller en utökningspunkt för en användardefinierad implementation av bildanalysen. |

## 3. Systemkrav

### Plattformar som stöds

- Operativsystem: Windows 10 / Windows 11.
- Webbläsare: Mozilla Firefox.
- Python: version 3.12 eller senare.
- PowerShell: krävs för installation och körning av programmet.

För närvarande stöder programmet endast Windows och Mozilla Firefox.

### Installera Python

1. Ladda ned installationsprogrammet för Python från den officiella webbplatsen:

   https://www.python.org/downloads/windows/

2. Kör installationsprogrammet.
3. Aktivera alternativet för att lägga till Python i PATH.
4. Kontrollera att Python Launcher är installerat.
5. Verifiera installationen i PowerShell:

```powershell
py --version
```

Kommandot bör visa Python 3.12 eller en senare version.

## 4. Installation

### 4.1. Klona kodförrådet

```powershell
git clone https://github.com/spamaa/firefox-agentai.git
cd firefox-agentai
```

### 4.2. Installera beroenden

Programmet använder den globala Python-installationen. Det kräver ingen virtuell miljö.

Projektets beroenden anges i `requirements.txt`.

Installera dem med följande kommando:

```powershell
py -m pip install -r requirements.txt
```

Följande Python-paket krävs:

- `pywin32`
- `mss`
- `Pillow`
- `psutil`
- `pywinauto`
- `openai`

Om ett nödvändigt bibliotek saknas installerar du det med Pythons globala pakethanterare:

```powershell
py -m pip install package_name
```

**Viktigt:** Kommandona ovan installerar paketen i den globala Python-miljön, inte i en virtuell miljö.

## 5. Konfiguration av OpenAI

För att använda OpenAI:s bildanalysklient behöver du en API-nyckel från OpenAI.

### 5.1. Skaffa en API-nyckel

1. Öppna OpenAI:s API-plattform:

   https://platform.openai.com/

2. Logga in på ditt konto.
3. Gå till avsnittet ”API Keys”.
4. Skapa en ny API-nyckel.
5. Kopiera nyckeln och förvara den på en säker plats.

### 5.2. Konfigurera API-nyckeln

Programmet läser API-nyckeln från miljövariabeln `OPENAI_API_KEY`.

För den aktuella PowerShell-sessionen:

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

För att konfigurera variabeln permanent för ditt Windows-användarkonto:

```powershell
setx OPENAI_API_KEY "your-api-key"
```

Öppna ett nytt PowerShell-fönster efter att du har använt `setx`.

**Säkerhetsvarning:**

- Ange aldrig din riktiga API-nyckel i `config.json`.
- Inkludera aldrig API-nycklar i commits som skickas till GitHub.
- Dela aldrig din API-nyckel offentligt.
- Inkludera inte riktiga API-nycklar i skärmbilder eller dokumentation.

### 5.3. API-fakturering och modellval

En ChatGPT-prenumeration inkluderar inte automatiskt användning av OpenAI:s API.

API-åtkomst och fakturering hanteras separat från ChatGPT-prenumerationer.

Användning av API:et kan kräva ett korrekt konfigurerat faktureringskonto och ett tillräckligt tillgängligt saldo.

API-kostnaderna beror på den valda modellen och antalet förfrågningar.

Miljövariabeln `OPENAI_MODEL` avgör vilken modell som används för analysen.

Exempel:

```powershell
$env:OPENAI_MODEL = "your-supported-model"
```

Använd en modell med bildanalysfunktioner som stöds av programmet.

## 6. Programkonfiguration

Programmets beteende styrs via `config.json`.

Konfigurationsfilen gör det möjligt för användare att ändra analysinstruktionerna och programinställningarna utan att ändra källkoden.

### Konfigurationsfält

| Fält | Beskrivning |
|---|---|
| `prompt` | Instruktioner som definierar vad AI-modellen ska göra med den tagna skärmbilden. |
| `viewport_path` | Sökvägen där skärmbilden sparas. Platsen kan anpassas. |
| `vision_client` | Väljer bildanalysklient: `manual`, `mock` eller `openai`. |
| `hotkey` | Konfigurerbart kortkommando som används för att starta en analys. |
| `exit_hotkey` | Konfigurerbart kortkommando som används för att avsluta programmet från konsolen. |

### Konfigurerbar lagringsplats för skärmbilder

Inställningen `viewport_path` anger var skärmbilden av det synliga området i Firefox sparas.

Exempel:

```json
"viewport_path": "captures/viewport.png"
```

Sökvägen kan ändras till en annan filplats genom att redigera `config.json`.

Detta gör det möjligt för användare att välja var skärmbilder ska lagras utan att ändra programmets källkod.

### Konfigurerbara kortkommandon

Programmets kortkommandon är inte hårdkodade i källkoden. Båda kortkommandona kan ändras i `config.json`.

- `hotkey` anger vilket kortkommando som används för att starta analysen av det synliga browserområdet.
- `exit_hotkey` anger vilket kortkommando som används för att avsluta programmet.

Exempel:

```json
"hotkey": "ctrl+alt+f12",
"exit_hotkey": "ctrl+c"
```

Dessa värden används i exempelkonfigurationen. Användare kan ersätta dem med andra tangentkombinationer som stöds.

Det konfigurerade kortkommandot för avslutning stänger programmet när PowerShell-konsolen har fokus. Det påverkar inte den vanliga kopieringsfunktionen för Ctrl+C i Firefox.

### Konfigurerbara prompter

Fältet `prompt` är särskilt viktigt.

Det definierar syftet med analysen och avgör hur AI-modellen ska tolka den tagna bilden.

Användare kan anpassa prompten för att använda programmet för olika uppgifter.

Agenten kan exempelvis konfigureras för att:

- Analysera tekniska intervjufrågor.
- Besvara frågor vid anställningsintervjuer.
- Förklara källkod som visas i webbläsaren.
- Analysera kompilatorfel och diagnostikmeddelanden.
- Sammanfatta artiklar.
- Översätta eller förklara synligt innehåll.
- Analysera teknisk dokumentation.

Inga ändringar i programmets källkod krävs för att anpassa programmet till dessa användningsområden.

### Exempel 1: Teknisk intervju om Embedded C

```json
{
    "prompt": "Analysera den bifogade skärmbilden.\n\nDen innehåller en fråga från en teknisk intervju om Embedded C (C-programmering för inbyggda system).\n\nLäs frågan och formulera ett kortfattat svar på engelska. Det ska inte ta mer än 2 minuter att läsa svaret.\n\nÖversätt inte frågan. Ge ett direkt svar på samma sätt som du skulle göra under en anställningsintervju.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

### Exempel 2: Allmänna intervjufrågor med svar på polska

```json
{
    "prompt": "Analysera den bifogade skärmbilden.\n\nDen innehåller en fråga från en anställningsintervju.\n\nLäs frågan och formulera ett kortfattat svar på polska. Det ska inte ta mer än 2 minuter att läsa svaret.\n\nÖversätt inte frågan. Ge ett direkt svar på samma sätt som du skulle göra under en anställningsintervju.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

Prompterna är skrivna på svenska, men de kan instruera modellen att svara på valfritt angivet språk.

**Viktigt:** Filen `config.json` får ändras fritt. Ändringar i denna konfigurationsfil betraktas inte som ändringar i källkoden enligt villkoren i FoxAgent Shareware License.

## 7. Användning

### 7.1. Förbereda Firefox

Exempel på HTML-sidor finns i följande katalog:

```text
sample_questions/
```

Ett exempel är:

```text
sample_questions/embedded_c_test_02.html
```

Innan du startar en analys ska du kontrollera att:

1. Firefox-fönstret innehåller exakt en flik: sidan som ska analyseras.
2. Hela Firefox-fönstret är synligt på skärmen.
3. Inget annat fönster täcker någon del av Firefox-fönstret.
4. Firefox-fönstret är aktivt och har tangentbordsfokus.
5. Firefox-fönstret behåller fokus under hela analysprocessen.

**Viktigt:**

- Tryck på det konfigurerade kortkommandot för analys när Firefox-fönstret som ska analyseras har tangentbordsfokus, inte när PowerShell-konsolen har fokus.
- Växla inte till ett annat program eller fönster under analysen.
- Minimera eller täck inte Firefox-fönstret medan skärmbilden tas.

Om flera Firefox-fönster är öppna ska du aktivera det fönster som innehåller sidan du vill analysera innan du trycker på kortkommandot för analys.

### 7.2. Starta programmet

Kör följande kommando från projektets rotkatalog:

```powershell
py .\src\main.py
```

Programmet visar licensinformation och startmeddelanden i PowerShell-konsolen.

### 7.3. Starta en analys

Tryck på kortkommandot som konfigurerats i fältet `hotkey` i `config.json`.

Exempelkonfigurationen använder följande kortkommando:

```text
Ctrl + Alt + F12
```

Programmet kommer att:

1. Identifiera det aktiva Firefox-fönstret.
2. Fastställa webbläsarens synliga område.
3. Ta en skärmbild av det synliga området.
4. Spara skärmbilden på den plats som anges av `viewport_path`.
5. Skicka skärmbilden till den konfigurerade bildanalysklienten.
6. Visa det mottagna svaret i konsolen.

### 7.4. Flera analyser

Du kan trycka på det konfigurerade kortkommandot för analys flera gånger under en och samma programsession för att återigen analysera det område som för tillfället är synligt i Firefox.

Vid varje förfrågan tas en skärmbild av det aktuella synliga området och skickas till den konfigurerade AI-modellen.

Analyserna utförs i tur och ordning.

Programmet utför inte flera analysförfrågningar samtidigt.

Om en tidigare analys fortfarande pågår ignoreras ytterligare tryckningar på kortkommandot för analys och följande meddelande visas:

```text
Analysis already running. Hotkey ignored.
```

När den tidigare analysen är klar kan kortkommandot användas igen.

### 7.5. Kortkommandon

Kortkommandona kan konfigureras via `config.json`.

| Konfigurationsfält | Exempelvärde | Åtgärd |
|---|---|---|
| `hotkey` | `Ctrl+Alt+F12` | Startar en ny analys av webbläsarens synliga område. |
| `exit_hotkey` | `Ctrl+C` | Avslutar programmet. |

Värdena som visas ovan är exempel från den medföljande konfigurationen. De är inte fasta kortkommandon i programmet.

**Viktigt:** Det konfigurerade kortkommandot för avslutning stänger programmet när PowerShell-konsolen har fokus. Ctrl+C behåller sin vanliga kopieringsfunktion i Firefox.

## 8. Exempelfrågor

Katalogen `sample_questions/` innehåller HTML-exempelsidor som är avsedda att demonstrera och testa programmets funktioner.

Dessa sidor kan öppnas i Firefox och analyseras med hjälp av den konfigurerade AI-prompten.

Exempel:

```text
sample_questions/
    embedded_c_test_02.html
```

Exemplen är inte begränsade till Embedded C. I princip kan allt innehåll som visas tydligt i Firefox synliga område analyseras.

## 9. Felhantering och felsökning

Programmet innehåller funktioner för att hantera vanliga problem som kan uppstå under användning.

Följande tabell beskriver några vanliga problem.

| Problem | Möjlig orsak | Föreslagen lösning |
|---|---|---|
| `OPENAI_API_KEY is not set` | Miljövariabeln för API-nyckeln saknas. | Konfigurera `OPENAI_API_KEY` i PowerShell. |
| `401 Incorrect API key` | API-nyckeln är ogiltig, har upphört att gälla eller är felaktig. | Skapa en ny API-nyckel och uppdatera miljövariabeln. |
| Inget svar på analysförfrågan | Konfigurationsproblem eller kommunikationsfel med API:et. | Kontrollera miljövariablerna, API-konfigurationen och nätverksanslutningen. |
| Firefox-fönstret hittades inte | Firefox körs inte eller så kan fönstret inte identifieras. | Starta Firefox och försök igen. |
| Det går inte att fastställa webbläsarens synliga område | Firefox-fönstrets position och storlek kunde inte fastställas. | Kontrollera Firefox-fönstrets tillstånd och synlighet. |
| Ogiltig konfiguration | Felaktiga eller saknade värden i `config.json`. | Kontrollera JSON-syntaxen och konfigurationsfälten. |
| `Analysis already running. Hotkey ignored.` | En tidigare analysförfrågan har ännu inte slutförts. | Vänta tills den pågående analysen är klar. |

Inkludera aldrig riktiga API-nycklar i diagnostikloggar, skärmbilder eller rapporter som delas offentligt.

## 10. Arkitektur

Programmet använder en modulär arkitektur där de enskilda komponenternas ansvarsområden är tydligt åtskilda.

### Bearbetningsflöde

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
Konsolutdata
```

### Komponenternas ansvarsområden

| Komponent | Ansvarsområde |
|---|---|
| `HotkeyListener` | Identifierar konfigurerade kortkommandon. |
| `FirefoxDetector` | Identifierar Firefox-fönster. |
| `FirefoxViewport` | Fastställer positionen och storleken på det synliga området i Firefox. |
| `ScreenCapture` | Tar en skärmbild av det angivna skärmområdet. |
| `VisionClient` | Definierar det abstrakta gränssnittet för bildanalys. |
| `ManualVisionClient` | Tillhandahåller en implementation för manuell analys. |
| `MockVisionClient` | Simulerar svar för teständamål. |
| `OpenAIVisionClient` | Kommunicerar med OpenAI:s API. |

### Utbyggbarhet

`VisionClient` är ett abstrakt gränssnitt.

Denna utformning gör det möjligt att lägga till ytterligare bildanalysklienter eller anpassade implementationer av analysfunktionen utan att behöva omarbeta övriga programkomponenter.

## 11. Köra tester

Projektet innehåller enhetstester för programmets enskilda komponenter samt integrationstester för OpenAI-klienten.

Testerna körs med hjälp av den globala Python-installationen.

Kör följande kommando från projektets rotkatalog för att köra hela testsviten:

```powershell
py -m unittest discover -s tests -v
```

Alternativet `-v` aktiverar detaljerad utdata och visar resultaten för varje enskilt test.

De nödvändiga beroendena måste vara installerade i den globala Python-miljön.

## 12. Begränsningar

Programmet har flera viktiga begränsningar som påverkar användningen.

### Skärmbildsbaserad analys

Agenten tar en skärmbild av det synliga innehållet på skärmen i stället för att hämta sidans innehåll direkt från Firefox.

Den utför inte följande åtgärder:

- Läser en webbsidas HTML-källkod.
- Läser eller använder webbläsarens DOM.
- Hämtar dolda sidelement.
- Rullar automatiskt genom en webbsida.
- Analyserar innehåll utanför det område som fångats på skärmbilden.

### Krav på fönstrets synlighet

Hela Firefox-fönstret som innehåller sidan som ska analyseras måste vara synligt.

Inget annat fönster får täcka det, inte ens delvis.

Programmet analyserar det skärmområde som har fångats på skärmbilden, inte ett isolerat webbläsardokument.

### Bildens läsbarhet

Analysens kvalitet beror på flera faktorer:

- Skärmupplösning.
- Textstorlek.
- Bildkvalitet.
- Innehållets synlighet.
- Kontrast och läsbarhet.

Innehåll som är för litet, dolt eller placerat utanför webbläsarens synliga område kanske inte kan tolkas korrekt.

### Begränsningar i AI-svar

AI-genererade svar kan innehålla fel eller felaktigheter.

Användare bör själva verifiera viktig teknisk information och inte betrakta AI-genererat innehåll som en informationskälla vars riktighet är garanterad.

## 13. Integritet och säkerhet

### Lagring av skärmbilder

Programmet sparar tagna skärmbilder lokalt.

Standardplatsen anges i `config.json`:

```json
"viewport_path": "captures/viewport.png"
```

Inställningen `viewport_path` kan ändras för att ange en annan lagringsplats för skärmbilder.

En skärmbild kan innehålla all information som visas i det synliga området i Firefox.

Användare bör kontrollera att skärmen inte visar någon känslig eller konfidentiell information innan en analys startas.

### Dataöverföring till OpenAI:s API

När bildanalysklienten `openai` används skickas den tagna skärmbilden till OpenAI:s API för analys.

Det innebär att information som är synlig på skärmbilden kan delas med en extern tjänst.

Användare bör granska tillämpliga policyer för dataanvändning och integritet för OpenAI:s API innan programmet används för att behandla konfidentiell information.

### Säker hantering av API-nyckeln

OpenAI:s API-nyckel måste lagras i en miljövariabel.

Inkludera aldrig API-nycklar i commits till kodförrådet eller i konfigurationsfiler.

### God praxis för hantering av kodförrådet

Innan du publicerar kodförrådet ska du kontrollera att det inte innehåller:

- Riktiga API-nycklar.
- Privata skärmbilder.
- Känsliga konfigurationsdata.
- Personlig eller konfidentiell information.

Katalogen `captures/` är avsedd för lokalt lagrade skärmbilder och bör inte innehålla privata bilder i commits till offentliga kodförråd.

## 14. Licens

Firefox AI Agent distribueras enligt **FoxAgent Shareware License, version 1.0**.

Programmet är INTE gratisprogram (freeware).

Rätten att installera och använda Programmet kräver betalning av en engångsavgift för licensen på minst 1,00 USD per användare och arbetsstation.

För varje enskilt användarkonto för vilket Programmet installeras krävs en separat licensavgift.

Varje fysisk dator och varje virtuell maskin betraktas som en separat arbetsstation.

Vidaredistribution av den ursprungliga, oförändrade versionen av Programmet är tillåten utan betalning eller föregående tillstånd från Upphovspersonen.

Ändringar av källkoden kräver Upphovspersonens uttryckliga skriftliga förhandsgodkännande samt betalning av en separat överenskommen licensavgift.

Ändringar av `config.json` är uttryckligen tillåtna utan ytterligare godkännande eller betalning.

De fullständiga licensvillkoren finns i:

```text
LICENSE.md
```

### Upphovsperson

**Grzegorz Dymek – GJP.data**

E-post: g_dymek@o2.pl

PayPal: https://paypal.me/foxagentai

---

**Firefox AI Agent – AI-baserat analysverktyg för webbläsarens synliga område**

**FoxAgent Shareware License – Version 1.0**