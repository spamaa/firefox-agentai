# Firefox AI Agent
### KI-gestütztes Analysetool für den sichtbaren Browserbereich

<p align="center">
  🌐 <strong>Sprachen</strong>
</p>

<p align="center">
  <a href="../../README.md">English</a> |
  <a href="README.ar.md">العربية</a> |
  <a href="README.cs.md">Čeština</a> |
  <strong>Deutsch</strong> |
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

Ein schlanker, Python-basierter KI-Agent, der den sichtbaren Bereich des Firefox-Browsers erfasst und die Bilderkennungsfunktionen von OpenAI nutzt, um Bildschirminhalte zu analysieren und kontextbezogene Antworten bereitzustellen.

Die Anwendung ermöglicht es Benutzern, sichtbare Browserinhalte durch Drücken einer konfigurierbaren Tastenkombination zu analysieren. Ihr Verhalten wird durch einen individuell anpassbaren Prompt gesteuert, sodass sie für unterschiedliche Zwecke eingesetzt werden kann, ohne den Anwendungscode ändern zu müssen.

Das Projekt ist unter dem Namen **foxagent** verfügbar.

---

## 1. Einführung

Firefox AI Agent ist eine Desktop-Anwendung, die Bildschirmaufnahmefunktionen mit KI-gestützter Bildanalyse kombiniert.

Die Anwendung greift nicht direkt auf die interne Seitenstruktur des Browsers zu. Stattdessen erfasst sie das sichtbare Firefox-Fenster und sendet den erstellten Screenshot an einen konfigurierbaren Vision-Client.

Das KI-Modell analysiert den Screenshot gemäß den in `config.json` definierten Anweisungen.

Die Anwendung ist ein KI-gestütztes Analysewerkzeug und kein autonomes System zur Browserautomatisierung.

Sie navigiert nicht selbstständig durch Websites, klickt keine Elemente an, füllt keine Formulare aus und führt keine Browseraktionen aus.

## 2. Funktionen

- Erfassung des sichtbaren Bereichs des Firefox-Browsers.
- Analyse von Screenshots mithilfe der Bilderkennungsfunktionen von OpenAI.
- Konfigurierbare KI-Prompts ohne Änderungen am Anwendungscode.
- Konfigurierbarer Speicherpfad für Screenshots.
- Konfigurierbare Tastenkombinationen.
- Drei Implementierungen des Vision-Clients: OpenAI, Mock und Manual.
- Mehrere aufeinanderfolgende Analysen innerhalb einer einzigen Anwendungssitzung.
- Schutz vor gleichzeitig ausgeführten Analyseanfragen.
- Lokale Speicherung von Screenshots.
- Modulare Architektur auf Grundlage einer abstrakten VisionClient-Schnittstelle.
- Unit-Tests und Integrationstests.

### Unterstützte Vision-Clients

| Client | Beschreibung |
|---|---|
| `openai` | Führt eine tatsächliche Bildanalyse über die OpenAI-API durch. |
| `mock` | Simuliert KI-Antworten zum Testen der Anwendung. |
| `manual` | Bietet einen Erweiterungspunkt für eine benutzerdefinierte Implementierung der Analyse. |

## 3. Voraussetzungen

### Unterstützte Plattformen

- Betriebssystem: Windows 10 / Windows 11.
- Browser: Mozilla Firefox.
- Python: Version 3.12 oder höher.
- PowerShell: Für die Installation und Ausführung der Anwendung erforderlich.

Derzeit unterstützt die Anwendung ausschließlich Windows und Mozilla Firefox.

### Installation von Python

1. Laden Sie das Python-Installationsprogramm von der offiziellen Website herunter:

   https://www.python.org/downloads/windows/

2. Führen Sie das Installationsprogramm aus.
3. Aktivieren Sie die Option zum Hinzufügen von Python zur Umgebungsvariable PATH.
4. Stellen Sie sicher, dass der Python Launcher installiert ist.
5. Überprüfen Sie die Installation in PowerShell:

```powershell
py --version
```

Der Befehl sollte Python 3.12 oder eine neuere Version anzeigen.

## 4. Installation

### 4.1. Repository klonen

```powershell
git clone https://github.com/spamaa/firefox-agentai.git
cd firefox-agentai
```

### 4.2. Abhängigkeiten installieren

Die Anwendung verwendet die globale Python-Installation. Eine virtuelle Umgebung ist nicht erforderlich.

Die Projektabhängigkeiten sind in `requirements.txt` aufgeführt.

Installieren Sie diese mit folgendem Befehl:

```powershell
py -m pip install -r requirements.txt
```

Die erforderlichen Python-Pakete sind:

- `pywin32`
- `mss`
- `Pillow`
- `psutil`
- `pywinauto`
- `openai`

Falls eine erforderliche Bibliothek fehlt, installieren Sie diese mithilfe des globalen Python-Paketmanagers:

```powershell
py -m pip install package_name
```

**Wichtig:** Die oben genannten Befehle installieren die Pakete in der globalen Python-Umgebung und nicht in einer virtuellen Umgebung.

## 5. OpenAI-Konfiguration

Um den OpenAI-Vision-Client zu verwenden, benötigen Sie einen OpenAI-API-Schlüssel.

### 5.1. API-Schlüssel erstellen

1. Öffnen Sie die OpenAI-API-Plattform:

   https://platform.openai.com/

2. Melden Sie sich bei Ihrem Konto an.
3. Navigieren Sie zum Bereich „API Keys“.
4. Erstellen Sie einen neuen API-Schlüssel.
5. Kopieren Sie den Schlüssel und bewahren Sie ihn sicher auf.

### 5.2. API-Schlüssel konfigurieren

Die Anwendung liest den API-Schlüssel aus der Umgebungsvariable `OPENAI_API_KEY`.

Für die aktuelle PowerShell-Sitzung:

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

Um die Variable dauerhaft für Ihr Windows-Benutzerkonto einzurichten:

```powershell
setx OPENAI_API_KEY "your-api-key"
```

Öffnen Sie nach der Verwendung von `setx` ein neues PowerShell-Fenster.

**Sicherheitshinweis:**

- Tragen Sie Ihren tatsächlichen API-Schlüssel niemals in `config.json` ein.
- Übertragen Sie API-Schlüssel niemals per Commit auf GitHub.
- Geben Sie Ihren API-Schlüssel niemals öffentlich weiter.
- Verwenden Sie keine echten API-Schlüssel in Screenshots oder Dokumentationen.

### 5.3. API-Abrechnung und Modellauswahl

Ein ChatGPT-Abonnement umfasst nicht automatisch die Nutzung der OpenAI-API.

Der API-Zugriff und die Abrechnung werden unabhängig von ChatGPT-Abonnements verwaltet.

Für die Nutzung der API können ein entsprechend eingerichtetes Abrechnungskonto und ein ausreichendes Guthaben erforderlich sein.

Die API-Kosten hängen vom ausgewählten Modell und der Anzahl der Anfragen ab.

Die Umgebungsvariable `OPENAI_MODEL` bestimmt, welches Modell für die Analyse verwendet wird.

Beispiel:

```powershell
$env:OPENAI_MODEL = "your-supported-model"
```

Verwenden Sie ein von der Anwendung unterstütztes Modell mit Bildanalysefunktionen.

## 6. Anwendungskonfiguration

Das Verhalten der Anwendung wird über `config.json` gesteuert.

Die Konfigurationsdatei ermöglicht es Benutzern, die Analyseanweisungen und Anwendungseinstellungen zu ändern, ohne den Quellcode bearbeiten zu müssen.

### Konfigurationsfelder

| Feld | Beschreibung |
|---|---|
| `prompt` | Anweisungen, die festlegen, wie das KI-Modell den erfassten Screenshot verarbeiten soll. |
| `viewport_path` | Pfad, unter dem der erfasste Screenshot gespeichert wird. Der Speicherort kann angepasst werden. |
| `vision_client` | Auswahl des Vision-Clients: `manual`, `mock` oder `openai`. |
| `hotkey` | Konfigurierbare Tastenkombination zum Starten einer Analyse. |
| `exit_hotkey` | Konfigurierbare Tastenkombination zum Beenden der Anwendung über die Konsole. |

### Konfigurierbarer Speicherort für Screenshots

Die Einstellung `viewport_path` legt fest, wo der Screenshot des sichtbaren Firefox-Bereichs gespeichert wird.

Beispiel:

```json
"viewport_path": "captures/viewport.png"
```

Durch Bearbeiten von `config.json` kann ein anderer Speicherpfad angegeben werden.

Dadurch können Benutzer den Speicherort der Screenshots auswählen, ohne den Quellcode der Anwendung ändern zu müssen.

### Konfigurierbare Tastenkombinationen

Die Tastenkombinationen der Anwendung sind nicht fest im Quellcode hinterlegt. Beide Tastenkombinationen können in `config.json` geändert werden.

- `hotkey` legt die Tastenkombination zum Starten der Analyse des sichtbaren Browserbereichs fest.
- `exit_hotkey` legt die Tastenkombination zum Beenden der Anwendung fest.

Beispiel:

```json
"hotkey": "ctrl+alt+f12",
"exit_hotkey": "ctrl+c"
```

Dies sind die in der Beispielkonfiguration verwendeten Werte. Benutzer können sie durch andere unterstützte Tastenkombinationen ersetzen.

Die konfigurierte Tastenkombination zum Beenden der Anwendung funktioniert, wenn die PowerShell-Konsole den Fokus hat. Sie setzt die standardmäßige Kopierfunktion von Strg+C in Firefox nicht außer Kraft.

### Konfigurierbare Prompts

Das Feld `prompt` ist besonders wichtig.

Es definiert den Zweck der Analyse und bestimmt, wie das KI-Modell das erfasste Bild interpretieren soll.

Benutzer können den Prompt individuell anpassen, um die Anwendung für unterschiedliche Aufgaben einzusetzen.

Beispielsweise kann der Agent für folgende Aufgaben konfiguriert werden:

- Analyse technischer Fragen aus Vorstellungsgesprächen.
- Beantwortung von Fragen aus Bewerbungsgesprächen.
- Erklärung von im Browser angezeigtem Quellcode.
- Analyse von Compilerfehlern und Diagnosemeldungen.
- Zusammenfassung von Artikeln.
- Übersetzung oder Erklärung sichtbarer Inhalte.
- Analyse technischer Dokumentationen.

Für die Anpassung an diese unterschiedlichen Anwendungsfälle sind keine Änderungen am Quellcode der Anwendung erforderlich.

### Beispiel 1: Technisches Vorstellungsgespräch zu Embedded C

```json
{
    "prompt": "Analysiere den beigefügten Screenshot.\n\nEr enthält eine technische Frage aus einem Vorstellungsgespräch zum Thema Embedded C.\n\nLies die Frage und formuliere eine prägnante Antwort auf Englisch. Die Lesezeit der Antwort sollte höchstens 2 Minuten betragen.\n\nÜbersetze die Frage nicht. Gib eine direkte Antwort im Stil eines Vorstellungsgesprächs.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

### Beispiel 2: Allgemeine Fragen aus Bewerbungsgesprächen mit Antworten auf Polnisch

```json
{
    "prompt": "Analysiere den beigefügten Screenshot.\n\nEr enthält eine Frage aus einem Vorstellungsgespräch.\n\nLies die Frage und formuliere eine prägnante Antwort auf Polnisch. Die Lesezeit der Antwort sollte höchstens 2 Minuten betragen.\n\nÜbersetze die Frage nicht. Gib eine direkte Antwort im Stil eines Vorstellungsgesprächs.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

Die Prompts sind auf Deutsch verfasst, können das Modell jedoch anweisen, in einer beliebigen vorgegebenen Sprache zu antworten.

**Wichtig:** Die Datei `config.json` darf frei geändert werden. Änderungen an dieser Konfigurationsdatei gelten gemäß der FoxAgent Shareware License nicht als Änderungen am Quellcode.

## 7. Verwendung

### 7.1. Firefox vorbereiten

HTML-Beispielseiten befinden sich im folgenden Verzeichnis:

```text
sample_questions/
```

Ein Beispiel ist:

```text
sample_questions/embedded_c_test_02.html
```

Stellen Sie vor dem Start einer Analyse sicher, dass:

1. Das Firefox-Fenster genau einen Tab enthält: die zu analysierende Seite.
2. Das Firefox-Fenster vollständig auf dem Bildschirm sichtbar ist.
3. Kein anderes Fenster einen Teil des Firefox-Fensters verdeckt.
4. Das Firefox-Fenster aktiv ist und den Tastaturfokus besitzt.
5. Das Firefox-Fenster während des gesamten Analysevorgangs den Fokus behält.

**Wichtig:**

- Drücken Sie die konfigurierte Tastenkombination zum Starten der Analyse, während das zu analysierende Firefox-Fenster den Tastaturfokus besitzt, und nicht, während die PowerShell-Konsole den Fokus hat.
- Wechseln Sie während der Analyse nicht zu einer anderen Anwendung oder einem anderen Fenster.
- Minimieren oder verdecken Sie das Firefox-Fenster nicht, während der Screenshot erstellt wird.

Falls mehrere Firefox-Fenster geöffnet sind, aktivieren Sie vor dem Drücken der Tastenkombination das Fenster mit der Seite, die Sie analysieren möchten.

### 7.2. Anwendung starten

Führen Sie im Stammverzeichnis des Projekts folgenden Befehl aus:

```powershell
py .\src\main.py
```

Die Anwendung zeigt ihre Lizenzinformationen und Startmeldungen in der PowerShell-Konsole an.

### 7.3. Analyse starten

Drücken Sie die Tastenkombination, die im Feld `hotkey` der Datei `config.json` konfiguriert ist.

In der Beispielkonfiguration wird folgende Tastenkombination verwendet:

```text
Ctrl + Alt + F12
```

Die Anwendung führt folgende Schritte aus:

1. Identifizierung des aktiven Firefox-Fensters.
2. Ermittlung des sichtbaren Browserbereichs.
3. Erfassung des sichtbaren Browserbereichs.
4. Speicherung des Screenshots am durch `viewport_path` angegebenen Speicherort.
5. Übermittlung des Screenshots an den konfigurierten Vision-Client.
6. Ausgabe der erhaltenen Antwort in der Konsole.

### 7.4. Mehrere Analysen

Sie können die konfigurierte Tastenkombination während einer einzigen Anwendungssitzung mehrmals drücken, um den jeweils aktuellen sichtbaren Firefox-Bereich erneut zu analysieren.

Bei jeder Anfrage wird der aktuelle sichtbare Browserbereich erfasst und an das konfigurierte KI-Modell übermittelt.

Die Analysen werden nacheinander ausgeführt.

Die Anwendung führt nicht mehrere Analyseanfragen gleichzeitig aus.

Falls eine vorherige Analyse noch läuft, wird ein erneutes Drücken der Tastenkombination ignoriert und folgende Meldung angezeigt:

```text
Analysis already running. Hotkey ignored.
```

Sobald die vorherige Analyse abgeschlossen ist, kann die Tastenkombination erneut verwendet werden.

### 7.5. Tastenkombinationen

Die Tastenkombinationen können über `config.json` konfiguriert werden.

| Konfigurationsfeld | Beispielwert | Aktion |
|---|---|---|
| `hotkey` | `Ctrl+Alt+F12` | Eine neue Analyse des sichtbaren Browserbereichs starten. |
| `exit_hotkey` | `Ctrl+C` | Die Anwendung beenden. |

Die oben angegebenen Werte sind Beispiele aus der mitgelieferten Konfiguration. Es handelt sich nicht um fest vorgegebene Tastenkombinationen der Anwendung.

**Wichtig:** Die konfigurierte Tastenkombination zum Beenden der Anwendung funktioniert, wenn die PowerShell-Konsole den Fokus hat. In Firefox behält Strg+C seine standardmäßige Kopierfunktion.

## 8. Beispielfragen

Das Verzeichnis `sample_questions/` enthält HTML-Beispielseiten, die zur Demonstration und zum Testen der Funktionen der Anwendung vorgesehen sind.

Diese Seiten können in Firefox geöffnet und mithilfe des konfigurierten KI-Prompts analysiert werden.

Beispiel:

```text
sample_questions/
    embedded_c_test_02.html
```

Die Beispiele sind nicht auf Embedded C beschränkt. Grundsätzlich können alle Inhalte analysiert werden, die im sichtbaren Firefox-Bereich deutlich dargestellt werden.

## 9. Fehlerbehandlung und Problembehebung

Die Anwendung verfügt über eine Fehlerbehandlung für häufig auftretende Probleme während des Betriebs.

Die folgende Tabelle beschreibt einige typische Probleme.

| Problem | Mögliche Ursache | Lösungsvorschlag |
|---|---|---|
| `OPENAI_API_KEY is not set` | Die Umgebungsvariable für den API-Schlüssel fehlt. | Konfigurieren Sie `OPENAI_API_KEY` in PowerShell. |
| `401 Incorrect API key` | Ungültiger, abgelaufener oder falscher API-Schlüssel. | Erstellen Sie einen neuen API-Schlüssel und aktualisieren Sie die Umgebungsvariable. |
| Keine Antwort auf die Analyseanfrage | Konfigurationsproblem oder Fehler bei der API-Kommunikation. | Überprüfen Sie die Umgebungsvariablen, die API-Konfiguration und die Netzwerkverbindung. |
| Firefox-Fenster nicht gefunden | Firefox wird nicht ausgeführt oder das Fenster kann nicht erkannt werden. | Starten Sie Firefox und versuchen Sie es erneut. |
| Sichtbarer Browserbereich kann nicht ermittelt werden | Die Fenstergeometrie von Firefox konnte nicht bestimmt werden. | Überprüfen Sie den Zustand und die Sichtbarkeit des Firefox-Fensters. |
| Ungültige Konfiguration | Fehlerhafte oder fehlende Werte in `config.json`. | Überprüfen Sie die JSON-Syntax und die Konfigurationsfelder. |
| `Analysis already running. Hotkey ignored.` | Eine vorherige Analyseanfrage wurde noch nicht abgeschlossen. | Warten Sie, bis die aktuelle Analyse abgeschlossen ist. |

Nehmen Sie niemals echte API-Schlüssel in Diagnoseprotokolle, Screenshots oder öffentlich zugängliche Berichte auf.

## 10. Architektur

Die Anwendung folgt einer modularen Architektur, bei der die Zuständigkeiten der einzelnen Komponenten klar voneinander getrennt sind.

### Verarbeitungsablauf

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
Konsolenausgabe
```

### Zuständigkeiten der Komponenten

| Komponente | Zuständigkeit |
|---|---|
| `HotkeyListener` | Erkennt konfigurierte Tastenkombinationen. |
| `FirefoxDetector` | Identifiziert Firefox-Fenster. |
| `FirefoxViewport` | Ermittelt die Geometrie des sichtbaren Firefox-Bereichs. |
| `ScreenCapture` | Erfasst den angegebenen Bildschirmbereich. |
| `VisionClient` | Definiert die abstrakte Schnittstelle für die Bildanalyse. |
| `ManualVisionClient` | Stellt eine Implementierung für die manuelle Analyse bereit. |
| `MockVisionClient` | Simuliert Antworten zu Testzwecken. |
| `OpenAIVisionClient` | Kommuniziert mit der OpenAI-API. |

### Erweiterbarkeit

`VisionClient` ist eine abstrakte Schnittstelle.

Dieser Aufbau ermöglicht die Integration zusätzlicher Vision-Clients oder benutzerdefinierter Analyseimplementierungen, ohne die übrigen Anwendungskomponenten neu konzipieren zu müssen.

## 11. Tests ausführen

Das Projekt enthält Unit-Tests für einzelne Anwendungskomponenten sowie Integrationstests für den OpenAI-Client.

Die Tests werden mithilfe der globalen Python-Installation ausgeführt.

Um die gesamte Testsuite aus dem Stammverzeichnis des Projekts auszuführen, verwenden Sie folgenden Befehl:

```powershell
py -m unittest discover -s tests -v
```

Die Option `-v` aktiviert die ausführliche Ausgabe und zeigt die einzelnen Testergebnisse an.

Die erforderlichen Abhängigkeiten müssen in der globalen Python-Umgebung installiert sein.

## 12. Einschränkungen

Die Anwendung unterliegt mehreren wichtigen betrieblichen Einschränkungen.

### Screenshot-basierte Analyse

Der Agent erfasst den sichtbaren Bildschirminhalt, anstatt den Seiteninhalt direkt aus Firefox abzurufen.

Der Agent führt folgende Aktionen nicht aus:

- Auslesen des HTML-Quellcodes einer Seite.
- Zugriff auf das DOM des Browsers.
- Abrufen ausgeblendeter Seitenelemente.
- Automatisches Scrollen durch eine Seite.
- Analyse von Inhalten außerhalb des erfassten sichtbaren Browserbereichs.

### Anforderungen an die Sichtbarkeit des Fensters

Das gesamte Firefox-Fenster mit der zu analysierenden Seite muss sichtbar sein.

Kein anderes Fenster darf es verdecken, auch nicht teilweise.

Die Anwendung analysiert den erfassten Bildschirmbereich und nicht ein isoliertes Browserdokument.

### Lesbarkeit des Bildes

Die Qualität der Analyse hängt von mehreren Faktoren ab:

- Bildschirmauflösung.
- Textgröße.
- Bildqualität.
- Sichtbarkeit der Inhalte.
- Kontrast und Lesbarkeit.

Inhalte, die zu klein, verdeckt oder außerhalb des sichtbaren Browserbereichs liegen, werden möglicherweise nicht korrekt interpretiert.

### Einschränkungen der KI-Antworten

KI-generierte Antworten können Fehler oder Ungenauigkeiten enthalten.

Benutzer sollten wichtige technische Informationen eigenständig überprüfen und KI-generierte Inhalte nicht als uneingeschränkt verlässliche Informationsquelle betrachten.

## 13. Datenschutz und Sicherheit

### Speicherung von Screenshots

Die Anwendung speichert erfasste Screenshots lokal.

Der Standardspeicherort ist in `config.json` festgelegt:

```json
"viewport_path": "captures/viewport.png"
```

Die Einstellung `viewport_path` kann geändert werden, um einen anderen Speicherort für Screenshots festzulegen.

Der Screenshot kann sämtliche Informationen enthalten, die im sichtbaren Firefox-Bereich angezeigt werden.

Benutzer sollten vor dem Start einer Analyse sicherstellen, dass auf dem Bildschirm keine sensiblen oder vertraulichen Informationen sichtbar sind.

### Datenübertragung an die OpenAI-API

Bei Verwendung des Vision-Clients `openai` wird der erfasste Screenshot zur Analyse an die OpenAI-API übermittelt.

Dies bedeutet, dass die im Screenshot sichtbaren Informationen an einen externen Dienst weitergegeben werden können.

Benutzer sollten die geltenden Richtlinien zur Datennutzung und zum Datenschutz der OpenAI-API prüfen, bevor sie die Anwendung mit vertraulichen Informationen verwenden.

### Sicherheit des API-Schlüssels

Der OpenAI-API-Schlüssel muss in einer Umgebungsvariable gespeichert werden.

Übertragen Sie API-Schlüssel niemals per Commit in das Repository und speichern Sie sie niemals in Konfigurationsdateien.

### Repository-Hygiene

Stellen Sie vor der Veröffentlichung des Repositorys sicher, dass es keine der folgenden Daten enthält:

- Echte API-Schlüssel.
- Private Screenshots.
- Sensible Konfigurationsdaten.
- Personenbezogene oder vertrauliche Informationen.

Das Verzeichnis `captures/` ist für lokal gespeicherte Screenshots vorgesehen und sollte bei Commits in öffentliche Repositorys keine privaten Bilder enthalten.

## 14. Lizenz

Firefox AI Agent wird unter der **FoxAgent Shareware License, Version 1.0** vertrieben.

Das Programm ist KEINE Freeware.

Das Recht zur Installation und Nutzung des Programms setzt die Zahlung einer einmaligen Lizenzgebühr von mindestens 1,00 USD pro Benutzer und Arbeitsplatz voraus.

Für jedes einzelne Benutzerkonto, für das das Programm installiert wird, ist eine separate Lizenzgebühr zu entrichten.

Jeder physische Computer und jede virtuelle Maschine gelten jeweils als separater Arbeitsplatz.

Die Weiterverbreitung der ursprünglichen, unveränderten Version des Programms ist ohne Zahlung und ohne vorherige Genehmigung des Autors gestattet.

Änderungen am Quellcode bedürfen der vorherigen ausdrücklichen schriftlichen Zustimmung des Autors sowie der Zahlung einer gesondert vereinbarten Lizenzgebühr.

Änderungen an `config.json` sind ausdrücklich ohne zusätzliche Zustimmung oder Zahlung gestattet.

Die vollständigen Lizenzbedingungen finden Sie in:

```text
LICENSE.md
```

### Autor

**Grzegorz Dymek – GJP.data**

E-Mail: g_dymek@o2.pl

PayPal: https://paypal.me/foxagentai

---

**Firefox AI Agent – KI-gestütztes Analysetool für den sichtbaren Browserbereich**

**FoxAgent Shareware License – Version 1.0**