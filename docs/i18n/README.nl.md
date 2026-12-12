# Firefox AI Agent
### AI-gestuurde analysetool voor het zichtbare browsergebied

<p align="center">
  🌐 <strong>Talen</strong>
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
  <strong>Nederlands</strong> |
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

Een lichtgewicht, op Python gebaseerde AI-agent die het zichtbare gebied van de Firefox-browser (de viewport) vastlegt en de beeldherkenningsmogelijkheden van OpenAI gebruikt om de inhoud van het scherm te analyseren en contextgerichte antwoorden te geven.

Met deze toepassing kunnen gebruikers de zichtbare browserinhoud analyseren door op een configureerbare sneltoets te drukken. Het gedrag van de toepassing wordt bepaald door een aanpasbare prompt, waardoor de toepassing voor verschillende doeleinden kan worden gebruikt zonder de toepassingscode te wijzigen.

Het project is beschikbaar onder de naam **foxagent**.

---

## 1. Inleiding

Firefox AI Agent is een desktoptoepassing die schermopnamefunctionaliteit combineert met AI-gestuurde beeldanalyse.

De toepassing heeft geen rechtstreekse interactie met de interne paginastructuur van de browser. In plaats daarvan legt de toepassing het zichtbare Firefox-venster vast en stuurt de resulterende schermafbeelding naar een configureerbare vision-client.

Het AI-model analyseert de schermafbeelding volgens de instructies die zijn vastgelegd in `config.json`.

De toepassing is een AI-gestuurde analysetool en geen autonoom systeem voor browserautomatisering.

De toepassing navigeert niet zelfstandig door websites, klikt niet op elementen, vult geen formulieren in en voert geen browseracties uit.

## 2. Functies

- Het zichtbare browsergebied van Firefox vastleggen.
- Schermafbeeldingen analyseren met behulp van de beeldherkenningsmogelijkheden van OpenAI.
- Configureerbare AI-prompts zonder wijzigingen aan de toepassingscode.
- Configureerbaar opslagpad voor schermafbeeldingen.
- Configureerbare sneltoetsen.
- Drie implementaties van de vision-client: OpenAI, Mock en Manual.
- Meerdere opeenvolgende analyses tijdens één toepassingssessie.
- Beveiliging tegen het gelijktijdig uitvoeren van meerdere analyseverzoeken.
- Lokale opslag van schermafbeeldingen.
- Modulaire architectuur gebaseerd op een abstracte VisionClient-interface.
- Unittests en integratietests.

### Ondersteunde vision-clients

| Client | Beschrijving |
|---|---|
| `openai` | Voert daadwerkelijke beeldanalyse uit met behulp van de OpenAI-API. |
| `mock` | Simuleert AI-antwoorden om de toepassing te testen. |
| `manual` | Biedt een uitbreidingspunt voor een door de gebruiker gedefinieerde implementatie van de analyse. |

## 3. Systeemvereisten

### Ondersteunde platforms

- Besturingssysteem: Windows 10 / Windows 11.
- Browser: Mozilla Firefox.
- Python: versie 3.12 of hoger.
- PowerShell: vereist voor de installatie en uitvoering van de toepassing.

Momenteel ondersteunt de toepassing uitsluitend Windows en Mozilla Firefox.

### Python installeren

1. Download het Python-installatieprogramma van de officiële website:

   https://www.python.org/downloads/windows/

2. Voer het installatieprogramma uit.
3. Schakel de optie in om Python aan PATH toe te voegen.
4. Zorg ervoor dat Python Launcher is geïnstalleerd.
5. Controleer de installatie in PowerShell:

```powershell
py --version
```

De opdracht moet Python 3.12 of een nieuwere versie weergeven.

## 4. Installatie

### 4.1. De repository klonen

```powershell
git clone https://github.com/spamaa/firefox-agentai.git
cd firefox-agentai
```

### 4.2. Afhankelijkheden installeren

De toepassing maakt gebruik van de globale Python-installatie. Een virtuele omgeving is niet vereist.

De afhankelijkheden van het project staan vermeld in `requirements.txt`.

Installeer deze met de volgende opdracht:

```powershell
py -m pip install -r requirements.txt
```

De vereiste Python-pakketten zijn:

- `pywin32`
- `mss`
- `Pillow`
- `psutil`
- `pywinauto`
- `openai`

Als een vereiste bibliotheek ontbreekt, installeer deze dan met behulp van de globale Python-pakketbeheerder:

```powershell
py -m pip install package_name
```

**Belangrijk:** De bovenstaande opdrachten installeren de pakketten in de globale Python-omgeving en niet in een virtuele omgeving.

## 5. OpenAI-configuratie

Om de OpenAI-vision-client te gebruiken, hebt u een OpenAI-API-sleutel nodig.

### 5.1. Een API-sleutel verkrijgen

1. Open het OpenAI-API-platform:

   https://platform.openai.com/

2. Meld u aan bij uw account.
3. Ga naar de sectie 'API Keys'.
4. Maak een nieuwe API-sleutel aan.
5. Kopieer de sleutel en bewaar deze op een veilige plaats.

### 5.2. De API-sleutel configureren

De toepassing leest de API-sleutel uit de omgevingsvariabele `OPENAI_API_KEY`.

Voor de huidige PowerShell-sessie:

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

Om de variabele permanent voor uw Windows-gebruikersaccount in te stellen:

```powershell
setx OPENAI_API_KEY "your-api-key"
```

Open na het gebruik van `setx` een nieuw PowerShell-venster.

**Beveiligingswaarschuwing:**

- Plaats uw daadwerkelijke API-sleutel nooit in `config.json`.
- Neem API-sleutels nooit op in commits die naar GitHub worden verzonden.
- Deel uw API-sleutel nooit openbaar.
- Neem geen echte API-sleutels op in schermafbeeldingen of documentatie.

### 5.3. API-facturering en modelselectie

Een ChatGPT-abonnement omvat niet automatisch het gebruik van de OpenAI-API.

De toegang tot de API en de bijbehorende facturering worden afzonderlijk van ChatGPT-abonnementen beheerd.

Voor het gebruik van de API kunnen een correct geconfigureerd factureringsaccount en voldoende beschikbaar saldo vereist zijn.

De API-kosten zijn afhankelijk van het geselecteerde model en het aantal verzoeken.

De omgevingsvariabele `OPENAI_MODEL` bepaalt welk model voor de analyse wordt gebruikt.

Bijvoorbeeld:

```powershell
$env:OPENAI_MODEL = "your-supported-model"
```

Gebruik een model met beeldanalysemogelijkheden dat door de toepassing wordt ondersteund.

## 6. Toepassingsconfiguratie

Het gedrag van de toepassing wordt bepaald door `config.json`.

Met het configuratiebestand kunnen gebruikers de analyse-instructies en toepassingsinstellingen wijzigen zonder de broncode aan te passen.

### Configuratievelden

| Veld | Beschrijving |
|---|---|
| `prompt` | Instructies die bepalen wat het AI-model met de gemaakte schermafbeelding moet doen. |
| `viewport_path` | Het pad waar de gemaakte schermafbeelding wordt opgeslagen. Deze locatie kan worden aangepast. |
| `vision_client` | Selecteert de vision-client: `manual`, `mock` of `openai`. |
| `hotkey` | Configureerbare sneltoets waarmee een analyse wordt gestart. |
| `exit_hotkey` | Configureerbare sneltoets waarmee de toepassing vanuit de console wordt afgesloten. |

### Configureerbare opslaglocatie voor schermafbeeldingen

De instelling `viewport_path` bepaalt waar de schermafbeelding van het zichtbare Firefox-gebied wordt opgeslagen.

Bijvoorbeeld:

```json
"viewport_path": "captures/viewport.png"
```

Het pad kan worden gewijzigd naar een andere bestandslocatie door `config.json` te bewerken.

Hierdoor kunnen gebruikers kiezen waar schermafbeeldingen worden opgeslagen zonder de broncode van de toepassing te wijzigen.

### Configureerbare sneltoetsen

De sneltoetsen van de toepassing zijn niet vastgelegd in de broncode. Beide sneltoetsen kunnen in `config.json` worden gewijzigd.

- `hotkey` bepaalt welke sneltoets wordt gebruikt om de analyse van het zichtbare browsergebied te starten.
- `exit_hotkey` bepaalt welke sneltoets wordt gebruikt om de toepassing af te sluiten.

Bijvoorbeeld:

```json
"hotkey": "ctrl+alt+f12",
"exit_hotkey": "ctrl+c"
```

Dit zijn de waarden die in de voorbeeldconfiguratie worden gebruikt. Gebruikers kunnen deze vervangen door andere ondersteunde toetscombinaties.

De geconfigureerde sneltoets voor het afsluiten beëindigt de toepassing wanneer de PowerShell-console de focus heeft. Deze sneltoets heeft geen invloed op de standaardfunctie van Ctrl+C voor het kopiëren in Firefox.

### Configureerbare prompts

Het veld `prompt` is bijzonder belangrijk.

Het definieert het doel van de analyse en bepaalt hoe het AI-model de vastgelegde afbeelding moet interpreteren.

Gebruikers kunnen de prompt aanpassen om de toepassing geschikt te maken voor verschillende taken.

De agent kan bijvoorbeeld worden geconfigureerd voor het:

- Analyseren van technische sollicitatievragen.
- Beantwoorden van sollicitatievragen.
- Uitleggen van broncode die in de browser wordt weergegeven.
- Analyseren van compilerfouten en diagnostische meldingen.
- Samenvatten van artikelen.
- Vertalen of uitleggen van zichtbare inhoud.
- Analyseren van technische documentatie.

Er zijn geen wijzigingen aan de broncode van de toepassing nodig om de toepassing voor deze verschillende doeleinden te gebruiken.

### Voorbeeld 1: Technisch sollicitatiegesprek over Embedded C

```json
{
    "prompt": "Analyseer de bijgevoegde schermafbeelding.\n\nDeze bevat een vraag uit een technisch sollicitatiegesprek over Embedded C.\n\nLees de vraag en formuleer een beknopt antwoord in het Engels. Het lezen van het antwoord mag niet langer dan 2 minuten duren.\n\nVertaal de vraag niet. Geef een direct antwoord zoals je dat tijdens een sollicitatiegesprek zou doen.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

### Voorbeeld 2: Algemene sollicitatievragen met antwoorden in het Pools

```json
{
    "prompt": "Analyseer de bijgevoegde schermafbeelding.\n\nDeze bevat een vraag uit een sollicitatiegesprek.\n\nLees de vraag en formuleer een beknopt antwoord in het Pools. Het lezen van het antwoord mag niet langer dan 2 minuten duren.\n\nVertaal de vraag niet. Geef een direct antwoord zoals je dat tijdens een sollicitatiegesprek zou doen.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

De prompts zijn in het Nederlands geschreven, maar kunnen het model instrueren om in elke gewenste taal te antwoorden.

**Belangrijk:** Het bestand `config.json` mag vrij worden gewijzigd. Wijzigingen aan dit configuratiebestand worden volgens de FoxAgent Shareware License niet beschouwd als wijzigingen aan de broncode.

## 7. Gebruik

### 7.1. Firefox voorbereiden

Voorbeelden van HTML-pagina's zijn beschikbaar in:

```text
sample_questions/
```

Een van de voorbeelden is:

```text
sample_questions/embedded_c_test_02.html
```

Controleer voordat u een analyse start of:

1. Het Firefox-venster precies één tabblad bevat: de pagina die moet worden geanalyseerd.
2. Het Firefox-venster volledig zichtbaar is op het scherm.
3. Geen enkel ander venster een deel van het Firefox-venster bedekt.
4. Het Firefox-venster actief is en de toetsenbordfocus heeft.
5. Het Firefox-venster gedurende het volledige analyseproces de focus behoudt.

**Belangrijk:**

- Druk op de geconfigureerde analysesneltoets wanneer het te analyseren Firefox-venster de toetsenbordfocus heeft, niet wanneer de PowerShell-console de focus heeft.
- Schakel tijdens de analyse niet over naar een andere toepassing of een ander venster.
- Minimaliseer of bedek het Firefox-venster niet terwijl de schermafbeelding wordt gemaakt.

Als er meerdere Firefox-vensters geopend zijn, activeer dan het specifieke venster met de pagina die u wilt analyseren voordat u op de analysesneltoets drukt.

### 7.2. De toepassing starten

Voer vanuit de hoofdmap van het project de volgende opdracht uit:

```powershell
py .\src\main.py
```

De toepassing geeft de licentie-informatie en opstartmeldingen weer in de PowerShell-console.

### 7.3. Een analyse starten

Druk op de sneltoets die is geconfigureerd in het veld `hotkey` van `config.json`.

De voorbeeldconfiguratie gebruikt:

```text
Ctrl + Alt + F12
```

De toepassing voert de volgende stappen uit:

1. Het actieve Firefox-venster identificeren.
2. Het zichtbare browsergebied bepalen.
3. Het zichtbare browsergebied vastleggen.
4. De schermafbeelding opslaan op de locatie die is opgegeven in `viewport_path`.
5. De schermafbeelding naar de geconfigureerde vision-client verzenden.
6. Het ontvangen antwoord in de console weergeven.

### 7.4. Meerdere analyses uitvoeren

U kunt tijdens één toepassingssessie meerdere keren op de geconfigureerde analysesneltoets drukken om het op dat moment zichtbare Firefox-gebied opnieuw te analyseren.

Bij elk verzoek wordt het huidige zichtbare browsergebied vastgelegd en naar het geconfigureerde AI-model verzonden.

De analyses worden na elkaar uitgevoerd.

De toepassing voert niet meerdere analyseverzoeken tegelijkertijd uit.

Als een eerdere analyse nog bezig is, wordt een nieuwe druk op de analysesneltoets genegeerd en verschijnt de volgende melding:

```text
Analysis already running. Hotkey ignored.
```

Zodra de vorige analyse is voltooid, kan de sneltoets opnieuw worden gebruikt.

### 7.5. Sneltoetsen

De sneltoetsen kunnen via `config.json` worden geconfigureerd.

| Configuratieveld | Voorbeeldwaarde | Actie |
|---|---|---|
| `hotkey` | `Ctrl+Alt+F12` | Een nieuwe analyse van het zichtbare browsergebied starten. |
| `exit_hotkey` | `Ctrl+C` | De toepassing afsluiten. |

De hierboven weergegeven waarden zijn voorbeelden uit de meegeleverde configuratie. Het zijn geen vaste sneltoetsen van de toepassing.

**Belangrijk:** De geconfigureerde sneltoets voor het afsluiten beëindigt de toepassing wanneer de PowerShell-console de focus heeft. Ctrl+C behoudt in Firefox de standaardfunctie voor het kopiëren.

## 8. Voorbeeldvragen

De map `sample_questions/` bevat HTML-voorbeeldpagina's die bedoeld zijn om de mogelijkheden van de toepassing te demonstreren en te testen.

Deze pagina's kunnen in Firefox worden geopend en met behulp van de geconfigureerde AI-prompt worden geanalyseerd.

Voorbeeld:

```text
sample_questions/
    embedded_c_test_02.html
```

De voorbeelden zijn niet beperkt tot Embedded C. In principe kan alle inhoud die duidelijk in het zichtbare browsergebied van Firefox wordt weergegeven, worden geanalyseerd.

## 9. Foutafhandeling en probleemoplossing

De toepassing bevat foutafhandeling voor veelvoorkomende problemen tijdens het gebruik.

De volgende tabel beschrijft enkele typische problemen.

| Probleem | Mogelijke oorzaak | Aanbevolen oplossing |
|---|---|---|
| `OPENAI_API_KEY is not set` | De omgevingsvariabele voor de API-sleutel ontbreekt. | Configureer `OPENAI_API_KEY` in PowerShell. |
| `401 Incorrect API key` | Ongeldige, verlopen of onjuiste API-sleutel. | Genereer een nieuwe API-sleutel en werk de omgevingsvariabele bij. |
| Geen antwoord op het analyseverzoek | Configuratieprobleem of mislukte communicatie met de API. | Controleer de omgevingsvariabelen, de API-configuratie en de netwerkverbinding. |
| Firefox-venster niet gevonden | Firefox is niet actief of het venster kan niet worden gedetecteerd. | Start Firefox en probeer het opnieuw. |
| Het zichtbare browsergebied kan niet worden bepaald | De positie en afmetingen van het Firefox-venster konden niet worden vastgesteld. | Controleer de status en zichtbaarheid van het Firefox-venster. |
| Ongeldige configuratie | Onjuiste of ontbrekende waarden in `config.json`. | Controleer de JSON-syntaxis en de configuratievelden. |
| `Analysis already running. Hotkey ignored.` | Een eerder analyseverzoek is nog niet voltooid. | Wacht totdat de huidige analyse is voltooid. |

Neem nooit echte API-sleutels op in diagnostische logbestanden, schermafbeeldingen of openbaar gedeelde rapporten.

## 10. Architectuur

De toepassing maakt gebruik van een modulaire architectuur waarin de verantwoordelijkheden van de afzonderlijke componenten duidelijk van elkaar zijn gescheiden.

### Verwerkingsstroom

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
Console-uitvoer
```

### Verantwoordelijkheden van de componenten

| Component | Verantwoordelijkheid |
|---|---|
| `HotkeyListener` | Detecteert de geconfigureerde sneltoetsen. |
| `FirefoxDetector` | Identificeert Firefox-vensters. |
| `FirefoxViewport` | Bepaalt de positie en afmetingen van het zichtbare Firefox-gebied. |
| `ScreenCapture` | Legt het opgegeven schermgebied vast. |
| `VisionClient` | Definieert de abstracte interface voor beeldanalyse. |
| `ManualVisionClient` | Biedt een implementatie voor handmatige analyse. |
| `MockVisionClient` | Simuleert antwoorden voor testdoeleinden. |
| `OpenAIVisionClient` | Communiceert met de OpenAI-API. |

### Uitbreidbaarheid

`VisionClient` is een abstracte interface.

Dankzij dit ontwerp kunnen aanvullende vision-clients of aangepaste analyse-implementaties worden toegevoegd zonder de overige componenten van de toepassing opnieuw te hoeven ontwerpen.

## 11. Tests uitvoeren

Het project bevat unittests voor de afzonderlijke toepassingscomponenten en integratietests voor de OpenAI-client.

De tests worden uitgevoerd met behulp van de globale Python-installatie.

Voer vanuit de hoofdmap van het project de volgende opdracht uit om de volledige testsuite uit te voeren:

```powershell
py -m unittest discover -s tests -v
```

De optie `-v` schakelt uitgebreide uitvoer in, waarbij de afzonderlijke testresultaten worden weergegeven.

De vereiste afhankelijkheden moeten in de globale Python-omgeving zijn geïnstalleerd.

## 12. Beperkingen

De toepassing heeft een aantal belangrijke operationele beperkingen.

### Analyse op basis van schermafbeeldingen

De agent legt de zichtbare scherminhoud vast in plaats van de pagina-inhoud rechtstreeks uit Firefox op te halen.

De agent voert de volgende handelingen niet uit:

- De HTML-broncode van een pagina lezen.
- Toegang verkrijgen tot de DOM van de browser.
- Verborgen pagina-elementen ophalen.
- Automatisch door een pagina scrollen.
- Inhoud buiten het vastgelegde browsergebied analyseren.

### Vereisten voor de zichtbaarheid van het venster

Het volledige Firefox-venster met de te analyseren pagina moet zichtbaar zijn.

Geen enkel ander venster mag het Firefox-venster bedekken, zelfs niet gedeeltelijk.

De toepassing analyseert het vastgelegde schermgebied en niet een afzonderlijk browserdocument.

### Leesbaarheid van de afbeelding

De kwaliteit van de analyse is afhankelijk van verschillende factoren:

- Schermresolutie.
- Tekstgrootte.
- Afbeeldingskwaliteit.
- Zichtbaarheid van de inhoud.
- Contrast en leesbaarheid.

Inhoud die te klein is, wordt afgedekt of zich buiten het zichtbare browsergebied bevindt, wordt mogelijk niet correct geïnterpreteerd.

### Beperkingen van AI-antwoorden

Door AI gegenereerde antwoorden kunnen fouten of onnauwkeurigheden bevatten.

Gebruikers dienen belangrijke technische informatie zelfstandig te controleren en mogen door AI gegenereerde inhoud niet beschouwen als een informatiebron waarvan de juistheid gegarandeerd is.

## 13. Privacy en beveiliging

### Opslag van schermafbeeldingen

De toepassing slaat gemaakte schermafbeeldingen lokaal op.

De standaardlocatie is opgegeven in `config.json`:

```json
"viewport_path": "captures/viewport.png"
```

De instelling `viewport_path` kan worden gewijzigd om een andere opslaglocatie voor schermafbeeldingen op te geven.

De schermafbeelding kan alle informatie bevatten die in het zichtbare browsergebied van Firefox wordt weergegeven.

Gebruikers dienen voordat zij een analyse starten te controleren of er geen gevoelige of vertrouwelijke informatie op het scherm zichtbaar is.

### Gegevensoverdracht naar de OpenAI-API

Bij gebruik van de vision-client `openai` wordt de gemaakte schermafbeelding voor analyse naar de OpenAI-API verzonden.

Dit betekent dat informatie die zichtbaar is op de schermafbeelding met een externe dienst kan worden gedeeld.

Gebruikers dienen het toepasselijke beleid van de OpenAI-API inzake gegevensgebruik en privacy te raadplegen voordat zij de toepassing gebruiken voor het verwerken van vertrouwelijke informatie.

### Beveiliging van de API-sleutel

De OpenAI-API-sleutel moet in een omgevingsvariabele worden opgeslagen.

Neem nooit API-sleutels op in commits naar de repository of in configuratiebestanden.

### Goed repositorybeheer

Controleer voordat u de repository publiceert of deze geen van de volgende gegevens bevat:

- Echte API-sleutels.
- Privéschermafbeeldingen.
- Gevoelige configuratiegegevens.
- Persoonlijke of vertrouwelijke informatie.

De map `captures/` is bedoeld voor lokaal opgeslagen schermafbeeldingen en mag bij commits naar een openbare repository geen privéafbeeldingen bevatten.

## 14. Licentie

Firefox AI Agent wordt gedistribueerd onder de **FoxAgent Shareware License, versie 1.0**.

Het Programma is GEEN freeware.

Het recht om het Programma te installeren en te gebruiken vereist de betaling van een eenmalige licentievergoeding van minimaal USD 1,00 per gebruiker per werkstation.

Voor elk afzonderlijk gebruikersaccount waarvoor het Programma wordt geïnstalleerd, is een afzonderlijke licentievergoeding verschuldigd.

Elke fysieke computer en elke virtuele machine wordt als een afzonderlijk werkstation beschouwd.

Herverdeling van de oorspronkelijke, ongewijzigde versie van het Programma is toegestaan zonder betaling of voorafgaande toestemming van de Auteur.

Wijziging van de broncode vereist de voorafgaande uitdrukkelijke schriftelijke toestemming van de Auteur en de betaling van een afzonderlijk overeengekomen licentievergoeding.

Het wijzigen van `config.json` is uitdrukkelijk toegestaan zonder aanvullende toestemming of betaling.

De volledige licentievoorwaarden zijn beschikbaar in:

```text
LICENSE.md
```

### Auteur

**Grzegorz Dymek – GJP.data**

E-mail: g_dymek@o2.pl

PayPal: https://paypal.me/foxagentai

---

**Firefox AI Agent – AI-gestuurde analysetool voor het zichtbare browsergebied**

**FoxAgent Shareware License – Versie 1.0**