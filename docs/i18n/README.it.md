# Firefox AI Agent
### Analizzatore dell’area visibile del browser basato sull’intelligenza artificiale

<p align="center">
  🌐 <strong>Lingue</strong>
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
  <strong>Italiano</strong> |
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

Un agente di intelligenza artificiale leggero, sviluppato in Python, che acquisisce l’area visibile del browser Firefox e utilizza le capacità di visione artificiale di OpenAI per analizzare i contenuti visualizzati sullo schermo e fornire risposte contestualizzate.

L’applicazione consente agli utenti di analizzare i contenuti visibili nel browser premendo una combinazione di tasti configurabile. Il suo comportamento è controllato tramite un prompt personalizzabile, che permette di utilizzarla per scopi diversi senza modificare il codice dell’applicazione.

Il progetto è disponibile con il nome **foxagent**.

---

## 1. Introduzione

Firefox AI Agent è un’applicazione desktop che combina le funzionalità di acquisizione dello schermo con l’analisi delle immagini basata sull’intelligenza artificiale.

L’applicazione non interagisce direttamente con la struttura interna delle pagine del browser. Acquisisce invece la finestra visibile di Firefox e invia lo screenshot ottenuto a un client di visione configurabile.

Il modello di IA analizza lo screenshot in base alle istruzioni definite in `config.json`.

L’applicazione è uno strumento di analisi basato sull’intelligenza artificiale, non un sistema autonomo di automazione del browser.

Non naviga autonomamente sui siti web, non fa clic sugli elementi, non compila moduli e non esegue azioni nel browser.

## 2. Funzionalità

- Acquisizione dell’area visibile del browser Firefox.
- Analisi degli screenshot mediante le capacità di visione artificiale di OpenAI.
- Prompt di IA configurabili senza modificare il codice dell’applicazione.
- Percorso di salvataggio degli screenshot configurabile.
- Scorciatoie da tastiera configurabili.
- Tre implementazioni del client di visione: OpenAI, Mock e Manual.
- Più analisi sequenziali durante una singola sessione dell’applicazione.
- Protezione contro l’esecuzione simultanea di più richieste di analisi.
- Salvataggio locale degli screenshot.
- Architettura modulare basata su un’interfaccia astratta VisionClient.
- Test unitari e test di integrazione.

### Client di visione supportati

| Client | Descrizione |
|---|---|
| `openai` | Esegue l’effettiva analisi delle immagini utilizzando l’API di OpenAI. |
| `mock` | Simula le risposte dell’IA per testare l’applicazione. |
| `manual` | Fornisce un punto di estensione per un’implementazione personalizzata dell’analisi definita dall’utente. |

## 3. Requisiti

### Piattaforme supportate

- Sistema operativo: Windows 10 / Windows 11.
- Browser: Mozilla Firefox.
- Python: versione 3.12 o successiva.
- PowerShell: necessario per l’installazione e l’esecuzione dell’applicazione.

Attualmente, l’applicazione supporta esclusivamente Windows e Mozilla Firefox.

### Installazione di Python

1. Scaricare il programma di installazione di Python dal sito web ufficiale:

   https://www.python.org/downloads/windows/

2. Eseguire il programma di installazione.
3. Abilitare l’opzione per aggiungere Python alla variabile d’ambiente PATH.
4. Assicurarsi che Python Launcher sia installato.
5. Verificare l’installazione in PowerShell:

```powershell
py --version
```

Il comando dovrebbe mostrare Python 3.12 o una versione successiva.

## 4. Installazione

### 4.1. Clonare il repository

```powershell
git clone https://github.com/spamaa/firefox-agentai.git
cd firefox-agentai
```

### 4.2. Installare le dipendenze

L’applicazione utilizza l’installazione globale di Python. Non richiede un ambiente virtuale.

Le dipendenze del progetto sono elencate in `requirements.txt`.

Installarle utilizzando il seguente comando:

```powershell
py -m pip install -r requirements.txt
```

I pacchetti Python richiesti sono:

- `pywin32`
- `mss`
- `Pillow`
- `psutil`
- `pywinauto`
- `openai`

Se manca una libreria necessaria, installarla utilizzando il gestore globale dei pacchetti Python:

```powershell
py -m pip install package_name
```

**Importante:** I comandi precedenti installano i pacchetti nell’ambiente Python globale, non in un ambiente virtuale.

## 5. Configurazione di OpenAI

Per utilizzare il client di visione di OpenAI è necessaria una chiave API di OpenAI.

### 5.1. Ottenere una chiave API

1. Aprire la piattaforma API di OpenAI:

   https://platform.openai.com/

2. Accedere al proprio account.
3. Passare alla sezione «API Keys».
4. Creare una nuova chiave API.
5. Copiare la chiave e conservarla in un luogo sicuro.

### 5.2. Configurare la chiave API

L’applicazione legge la chiave API dalla variabile d’ambiente `OPENAI_API_KEY`.

Per la sessione corrente di PowerShell:

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

Per configurare la variabile in modo permanente per il proprio account utente Windows:

```powershell
setx OPENAI_API_KEY "your-api-key"
```

Dopo aver utilizzato `setx`, aprire una nuova finestra di PowerShell.

**Avviso di sicurezza:**

- Non inserire mai la propria chiave API reale in `config.json`.
- Non includere mai chiavi API nei commit inviati a GitHub.
- Non condividere mai pubblicamente la propria chiave API.
- Non includere chiavi API reali negli screenshot o nella documentazione.

### 5.3. Fatturazione dell’API e selezione del modello

Un abbonamento a ChatGPT non include automaticamente l’utilizzo dell’API di OpenAI.

L’accesso all’API e la relativa fatturazione sono gestiti separatamente dagli abbonamenti a ChatGPT.

L’utilizzo dell’API può richiedere un account di fatturazione configurato correttamente e un credito disponibile sufficiente.

I costi dell’API dipendono dal modello selezionato e dal numero di richieste.

La variabile d’ambiente `OPENAI_MODEL` determina quale modello viene utilizzato per l’analisi.

Ad esempio:

```powershell
$env:OPENAI_MODEL = "your-supported-model"
```

Utilizzare un modello dotato di capacità di visione artificiale e supportato dall’applicazione.

## 6. Configurazione dell’applicazione

Il comportamento dell’applicazione è controllato tramite `config.json`.

Il file di configurazione consente agli utenti di modificare le istruzioni di analisi e le impostazioni dell’applicazione senza modificare il codice sorgente.

### Campi di configurazione

| Campo | Descrizione |
|---|---|
| `prompt` | Istruzioni che definiscono ciò che il modello di IA deve fare con lo screenshot acquisito. |
| `viewport_path` | Percorso in cui viene salvato lo screenshot acquisito. Questa posizione può essere personalizzata. |
| `vision_client` | Seleziona il client di visione: `manual`, `mock` oppure `openai`. |
| `hotkey` | Scorciatoia da tastiera configurabile utilizzata per avviare un’analisi. |
| `exit_hotkey` | Scorciatoia da tastiera configurabile utilizzata per terminare l’applicazione dalla console. |

### Percorso di salvataggio degli screenshot configurabile

L’impostazione `viewport_path` specifica dove viene salvato lo screenshot dell’area visibile di Firefox.

Ad esempio:

```json
"viewport_path": "captures/viewport.png"
```

Il percorso può essere modificato per salvare il file in un’altra posizione intervenendo su `config.json`.

Questo consente agli utenti di scegliere dove salvare gli screenshot senza modificare il codice sorgente dell’applicazione.

### Scorciatoie da tastiera configurabili

Le scorciatoie da tastiera dell’applicazione non sono definite in modo fisso nel codice sorgente. Entrambe le scorciatoie possono essere modificate in `config.json`.

- `hotkey` specifica la scorciatoia utilizzata per avviare l’analisi dell’area visibile del browser.
- `exit_hotkey` specifica la scorciatoia utilizzata per terminare l’applicazione.

Ad esempio:

```json
"hotkey": "ctrl+alt+f12",
"exit_hotkey": "ctrl+c"
```

Questi sono i valori utilizzati nella configurazione di esempio. Gli utenti possono sostituirli con altre combinazioni di tasti supportate.

La scorciatoia di uscita configurata termina l’applicazione quando la console PowerShell ha il focus. Non interferisce con la funzione standard di copia di Ctrl+C in Firefox.

### Prompt configurabili

Il campo `prompt` è particolarmente importante.

Definisce lo scopo dell’analisi e determina come il modello di IA deve interpretare l’immagine acquisita.

Gli utenti possono personalizzare il prompt per adattare l’applicazione a diverse attività.

Ad esempio, l’agente può essere configurato per:

- Analizzare le domande di colloqui tecnici.
- Rispondere alle domande dei colloqui di lavoro.
- Spiegare il codice sorgente visualizzato nel browser.
- Analizzare gli errori del compilatore e i messaggi di diagnostica.
- Riassumere articoli.
- Tradurre o spiegare i contenuti visibili.
- Analizzare la documentazione tecnica.

Non è necessario modificare il codice sorgente dell’applicazione per adattarla a questi diversi casi d’uso.

### Esempio 1: Colloquio tecnico su Embedded C

```json
{
    "prompt": "Analizza lo screenshot allegato.\n\nContiene una domanda di un colloquio tecnico su Embedded C.\n\nLeggi la domanda e prepara una risposta concisa in inglese. La lettura della risposta non deve richiedere più di 2 minuti.\n\nNon tradurre la domanda. Fornisci una risposta diretta, come faresti durante un colloquio di lavoro.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

### Esempio 2: Domande generali di un colloquio di lavoro con risposte in polacco

```json
{
    "prompt": "Analizza lo screenshot allegato.\n\nContiene una domanda di un colloquio di lavoro.\n\nLeggi la domanda e prepara una risposta concisa in polacco. La lettura della risposta non deve richiedere più di 2 minuti.\n\nNon tradurre la domanda. Fornisci una risposta diretta, come faresti durante un colloquio di lavoro.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

I prompt sono scritti in italiano, ma possono indicare al modello di rispondere in qualsiasi lingua specificata.

**Importante:** Il file `config.json` può essere modificato liberamente. Le modifiche apportate a questo file di configurazione non sono considerate modifiche al codice sorgente ai sensi della FoxAgent Shareware License.

## 7. Utilizzo

### 7.1. Preparazione di Firefox

Le pagine HTML di esempio sono disponibili nella seguente directory:

```text
sample_questions/
```

Uno degli esempi è:

```text
sample_questions/embedded_c_test_02.html
```

Prima di avviare un’analisi, assicurarsi che:

1. La finestra di Firefox contenga esattamente una scheda: la pagina da analizzare.
2. La finestra di Firefox sia completamente visibile sullo schermo.
3. Nessun’altra finestra copra una qualsiasi parte della finestra di Firefox.
4. La finestra di Firefox sia attiva e abbia il focus della tastiera.
5. La finestra di Firefox mantenga il focus durante l’intero processo di analisi.

**Importante:**

- Premere la scorciatoia configurata per l’analisi quando la finestra di Firefox da analizzare ha il focus della tastiera, non quando il focus è sulla console PowerShell.
- Non passare a un’altra applicazione o finestra durante l’analisi.
- Non ridurre a icona né coprire la finestra di Firefox durante l’acquisizione dello screenshot.

Se sono aperte più finestre di Firefox, attivare la finestra specifica contenente la pagina che si desidera analizzare prima di premere la scorciatoia di analisi.

### 7.2. Avvio dell’applicazione

Dalla directory principale del progetto, eseguire il seguente comando:

```powershell
py .\src\main.py
```

L’applicazione visualizza le informazioni relative alla licenza e i messaggi di avvio nella console PowerShell.

### 7.3. Avvio di un’analisi

Premere la scorciatoia da tastiera configurata nel campo `hotkey` di `config.json`.

La configurazione di esempio utilizza:

```text
Ctrl + Alt + F12
```

L’applicazione eseguirà le seguenti operazioni:

1. Identificherà la finestra di Firefox attiva.
2. Determinerà l’area visibile del browser.
3. Acquisirà l’area visibile del browser.
4. Salverà lo screenshot nella posizione specificata da `viewport_path`.
5. Invierà lo screenshot al client di visione configurato.
6. Visualizzerà la risposta ottenuta nella console.

### 7.4. Analisi multiple

È possibile premere più volte la scorciatoia di analisi configurata durante una singola sessione dell’applicazione per analizzare nuovamente l’area attualmente visibile di Firefox.

Ogni richiesta acquisisce l’area visibile corrente del browser e la invia al modello di IA configurato.

Le analisi vengono eseguite in sequenza.

L’applicazione non esegue più richieste di analisi contemporaneamente.

Se un’analisi precedente è ancora in corso, un’ulteriore pressione della scorciatoia di analisi viene ignorata e viene visualizzato il seguente messaggio:

```text
Analysis already running. Hotkey ignored.
```

Una volta completata l’analisi precedente, è possibile utilizzare nuovamente la scorciatoia.

### 7.5. Scorciatoie da tastiera

Le scorciatoie da tastiera possono essere configurate tramite `config.json`.

| Campo di configurazione | Valore di esempio | Azione |
|---|---|---|
| `hotkey` | `Ctrl+Alt+F12` | Avvia una nuova analisi dell’area visibile del browser. |
| `exit_hotkey` | `Ctrl+C` | Termina l’applicazione. |

I valori mostrati sopra sono esempi tratti dalla configurazione fornita. Non sono scorciatoie fisse dell’applicazione.

**Importante:** La scorciatoia di uscita configurata termina l’applicazione quando la console PowerShell ha il focus. Ctrl+C mantiene la propria funzione standard di copia in Firefox.

## 8. Domande di esempio

La directory `sample_questions/` contiene pagine HTML di esempio destinate a dimostrare e testare le funzionalità dell’applicazione.

Queste pagine possono essere aperte in Firefox e analizzate utilizzando il prompt di IA configurato.

Esempio:

```text
sample_questions/
    embedded_c_test_02.html
```

Gli esempi non si limitano a Embedded C. Potenzialmente, è possibile analizzare qualsiasi contenuto visualizzato chiaramente nell’area visibile di Firefox.

## 9. Gestione degli errori e risoluzione dei problemi

L’applicazione include meccanismi di gestione degli errori per i problemi operativi più comuni.

La tabella seguente descrive alcuni problemi tipici.

| Problema | Possibile causa | Soluzione suggerita |
|---|---|---|
| `OPENAI_API_KEY is not set` | Variabile d’ambiente della chiave API mancante. | Configurare `OPENAI_API_KEY` in PowerShell. |
| `401 Incorrect API key` | Chiave API non valida, scaduta o errata. | Generare una nuova chiave API e aggiornare la variabile d’ambiente. |
| Nessuna risposta all’analisi | Problema di configurazione o errore di comunicazione con l’API. | Controllare le variabili d’ambiente, la configurazione dell’API e la connessione di rete. |
| Finestra di Firefox non trovata | Firefox non è in esecuzione oppure la sua finestra non può essere rilevata. | Avviare Firefox e riprovare. |
| Impossibile determinare l’area visibile del browser | Non è stato possibile determinare la geometria della finestra di Firefox. | Controllare lo stato e la visibilità della finestra di Firefox. |
| Configurazione non valida | Valori errati o mancanti in `config.json`. | Controllare la sintassi JSON e i campi di configurazione. |
| `Analysis already running. Hotkey ignored.` | Una richiesta di analisi precedente non è ancora terminata. | Attendere il completamento dell’analisi in corso. |

Non includere mai chiavi API reali nei log di diagnostica, negli screenshot o nei rapporti condivisi pubblicamente.

## 10. Architettura

L’applicazione adotta un’architettura modulare in cui le responsabilità dei singoli componenti sono chiaramente separate.

### Flusso di elaborazione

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
Output della console
```

### Responsabilità dei componenti

| Componente | Responsabilità |
|---|---|
| `HotkeyListener` | Rileva le scorciatoie da tastiera configurate. |
| `FirefoxDetector` | Identifica le finestre di Firefox. |
| `FirefoxViewport` | Determina la geometria dell’area visibile di Firefox. |
| `ScreenCapture` | Acquisisce la regione specificata dello schermo. |
| `VisionClient` | Definisce l’interfaccia astratta per l’analisi delle immagini. |
| `ManualVisionClient` | Fornisce un’implementazione dell’analisi manuale. |
| `MockVisionClient` | Simula le risposte a scopo di test. |
| `OpenAIVisionClient` | Comunica con l’API di OpenAI. |

### Estensibilità

`VisionClient` è un’interfaccia astratta.

Questa struttura consente di introdurre ulteriori client di visione o implementazioni personalizzate dell’analisi senza dover riprogettare gli altri componenti dell’applicazione.

## 11. Esecuzione dei test

Il progetto include test unitari per i singoli componenti dell’applicazione e test di integrazione per il client OpenAI.

I test vengono eseguiti utilizzando l’installazione globale di Python.

Per eseguire l’intera suite di test dalla directory principale del progetto:

```powershell
py -m unittest discover -s tests -v
```

L’opzione `-v` abilita l’output dettagliato, mostrando i risultati dei singoli test.

Nell’ambiente Python globale devono essere installate le dipendenze necessarie.

## 12. Limitazioni

L’applicazione presenta alcune importanti limitazioni operative.

### Analisi basata sugli screenshot

L’agente acquisisce il contenuto visibile sullo schermo anziché recuperare il contenuto della pagina direttamente da Firefox.

Non esegue le seguenti operazioni:

- Lettura del codice sorgente HTML di una pagina.
- Accesso al DOM del browser.
- Recupero degli elementi nascosti di una pagina.
- Scorrimento automatico di una pagina.
- Analisi dei contenuti esterni all’area visibile acquisita.

### Requisiti di visibilità della finestra

L’intera finestra di Firefox contenente la pagina da analizzare deve essere visibile.

Nessun’altra finestra deve coprirla, nemmeno parzialmente.

L’applicazione analizza la regione dello schermo acquisita, non un documento del browser isolato.

### Leggibilità dell’immagine

La qualità dell’analisi dipende da diversi fattori:

- Risoluzione dello schermo.
- Dimensione del testo.
- Qualità dell’immagine.
- Visibilità dei contenuti.
- Contrasto e leggibilità.

I contenuti troppo piccoli, coperti o situati al di fuori dell’area visibile del browser potrebbero non essere interpretati correttamente.

### Limitazioni delle risposte dell’IA

Le risposte generate dall’intelligenza artificiale possono contenere errori o imprecisioni.

Gli utenti dovrebbero verificare autonomamente le informazioni tecniche importanti e non considerare i contenuti generati dall’IA come una fonte di informazioni la cui correttezza sia garantita.

## 13. Privacy e sicurezza

### Salvataggio degli screenshot

L’applicazione salva localmente gli screenshot acquisiti.

Il percorso predefinito è specificato in `config.json`:

```json
"viewport_path": "captures/viewport.png"
```

L’impostazione `viewport_path` può essere modificata per specificare un percorso di salvataggio degli screenshot differente.

Lo screenshot può contenere qualsiasi informazione visibile nell’area di visualizzazione di Firefox.

Prima di avviare un’analisi, gli utenti dovrebbero verificare che sullo schermo non siano presenti informazioni sensibili o riservate.

### Trasmissione dei dati all’API di OpenAI

Quando si utilizza il client di visione `openai`, lo screenshot acquisito viene trasmesso all’API di OpenAI per l’analisi.

Ciò significa che le informazioni visibili nello screenshot potrebbero essere condivise con un servizio esterno.

Prima di utilizzare l’applicazione con informazioni riservate, gli utenti dovrebbero consultare le politiche applicabili all’API di OpenAI in materia di utilizzo dei dati e privacy.

### Sicurezza della chiave API

La chiave API di OpenAI deve essere memorizzata in una variabile d’ambiente.

Non includere mai chiavi API nei commit del repository o nei file di configurazione.

### Buone pratiche per la gestione del repository

Prima di pubblicare il repository, assicurarsi che non contenga:

- Chiavi API reali.
- Screenshot privati.
- Dati di configurazione sensibili.
- Informazioni personali o riservate.

La directory `captures/` è destinata al salvataggio locale degli screenshot e non dovrebbe contenere immagini private nei commit di repository pubblici.

## 14. Licenza

Firefox AI Agent è distribuito ai sensi della **FoxAgent Shareware License, versione 1.0**.

Il Programma NON è un software gratuito (freeware).

Il diritto di installare e utilizzare il Programma è subordinato al pagamento di un canone di licenza una tantum di almeno 1,00 USD per utente e per postazione di lavoro.

Per ogni singolo account utente per il quale viene installato il Programma è richiesto il pagamento di un canone di licenza separato.

Ogni computer fisico e ogni macchina virtuale sono considerati postazioni di lavoro distinte.

La ridistribuzione della versione originale e non modificata del Programma è consentita senza alcun pagamento né autorizzazione preventiva da parte dell’Autore.

La modifica del codice sorgente richiede il previo consenso espresso e scritto dell’Autore, nonché il pagamento di un canone di licenza concordato separatamente.

La modifica di `config.json` è espressamente consentita senza ulteriori autorizzazioni o pagamenti.

Le condizioni complete della licenza sono disponibili in:

```text
LICENSE.md
```

### Autore

**Grzegorz Dymek – GJP.data**

E-mail: g_dymek@o2.pl

PayPal: https://paypal.me/foxagentai

---

**Firefox AI Agent – Analizzatore dell’area visibile del browser basato sull’intelligenza artificiale**

**FoxAgent Shareware License – Versione 1.0**