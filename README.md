# Firefox AI Agent
### AI-powered browser viewport analyzer

# Firefox AI Agent
### AI-powered browser viewport analyzer

<p align="center">
  🌐 <strong>Languages</strong>
</p>

<p align="center">
  <strong>English</strong> |
  <a href="docs/i18n/README.ar.md">العربية</a> |
  <a href="docs/i18n/README.cs.md">Čeština</a> |
  <a href="docs/i18n/README.de.md">Deutsch</a> |
  <a href="docs/i18n/README.es.md">Español</a> |
  <a href="docs/i18n/README.fr.md">Français</a> |
  <a href="docs/i18n/README.hi.md">हिन्दी</a> |
  <a href="docs/i18n/README.id.md">Bahasa Indonesia</a> |
  <a href="docs/i18n/README.it.md">Italiano</a> |
  <a href="docs/i18n/README.ja.md">日本語</a>
  <br>
  <a href="docs/i18n/README.ko.md">한국어</a> |
  <a href="docs/i18n/README.nl.md">Nederlands</a> |
  <a href="docs/i18n/README.pl.md">Polski</a> |
  <a href="docs/i18n/README.pt.md">Português</a> |
  <a href="docs/i18n/README.ru.md">Русский</a> |
  <a href="docs/i18n/README.sv.md">Svenska</a> |
  <a href="docs/i18n/README.tr.md">Türkçe</a> |
  <a href="docs/i18n/README.uk.md">Українська</a> |
  <a href="docs/i18n/README.zh-CN.md">简体中文</a> |
  <a href="docs/i18n/README.zh-TW.md">繁體中文</a>
</p>

---

A lightweight Python-based AI agent that captures the Firefox browser viewport and uses OpenAI's vision capabilities to analyze on-screen content and provide contextual responses.

The application allows users to analyze visible browser content by pressing a configurable keyboard shortcut. Its behavior is controlled by a customizable prompt, allowing it to serve different purposes without modifying the application code.

The project is available as **foxagent**.

---

## 1. Introduction

Firefox AI Agent is a desktop application that combines screen capture functionality with AI-powered image analysis.

The application does not directly interact with the browser's internal page structure. Instead, it captures the visible Firefox window and sends the resulting screenshot to a configurable vision client.

The AI model analyzes the screenshot according to instructions defined in `config.json`.

The application is an AI-powered analysis tool, not an autonomous browser automation system.

It does not independently navigate websites, click elements, fill out forms, or execute browser actions.

## 2. Features

- Capture the visible Firefox browser viewport.
- Analyze screenshots using OpenAI vision capabilities.
- Configurable AI prompts without modifying application code.
- Configurable screenshot storage path.
- Configurable keyboard shortcuts.
- Three vision client implementations: OpenAI, Mock, and Manual.
- Multiple sequential analyses during a single application session.
- Protection against concurrent analysis requests.
- Local screenshot storage.
- Modular architecture based on an abstract VisionClient interface.
- Unit tests and integration tests.

### Supported Vision Clients

| Client | Description |
|---|---|
| `openai` | Performs actual image analysis using OpenAI API. |
| `mock` | Simulates AI responses for application testing. |
| `manual` | Provides an extension point for a custom user-defined analysis implementation. |

## 3. Requirements

### Supported platforms

- Operating system: Windows 10 / Windows 11.
- Browser: Mozilla Firefox.
- Python: 3.12 or newer.
- PowerShell: Required for installation and application execution.

Currently, the application supports Windows and Mozilla Firefox only.

### Installing Python

1. Download the Python installer from the official website:

   https://www.python.org/downloads/windows/

2. Run the installer.
3. Enable the option to add Python to PATH.
4. Make sure Python Launcher is installed.
5. Verify the installation in PowerShell:

```powershell
py --version
```

The command should display Python 3.12 or a newer version.

## 4. Installation

### 4.1. Clone the repository

```powershell
git clone https://github.com/spamaa/firefox-agentai.git
cd firefox-agentai
```

### 4.2. Install dependencies

The application uses the global Python installation. It does not require a virtual environment.

The project dependencies are listed in `requirements.txt`.

Install them using:

```powershell
py -m pip install -r requirements.txt
```

The required Python packages are:

- `pywin32`
- `mss`
- `Pillow`
- `psutil`
- `pywinauto`
- `openai`

If a required library is missing, install it using the global Python package manager:

```powershell
py -m pip install package_name
```

**Important:** The commands above install packages into the global Python environment, not into a virtual environment.

## 5. OpenAI Configuration

To use the OpenAI vision client, you need an OpenAI API key.

### 5.1. Obtain an API key

1. Open the OpenAI API Platform:

   https://platform.openai.com/

2. Sign in to your account.
3. Navigate to the API Keys section.
4. Create a new API key.
5. Copy the key and store it securely.

### 5.2. Configure the API key

The application reads the API key from the `OPENAI_API_KEY` environment variable.

For the current PowerShell session:

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

To configure the variable permanently for your Windows user account:

```powershell
setx OPENAI_API_KEY "your-api-key"
```

After using `setx`, open a new PowerShell window.

**Security warning:**

- Never put your actual API key in `config.json`.
- Never commit API keys to GitHub.
- Never share your API key publicly.
- Do not include real API keys in screenshots or documentation.

### 5.3. API billing and model selection

A ChatGPT subscription does not automatically include OpenAI API usage.

API access and billing are managed separately from ChatGPT subscriptions.

Using the API may require an appropriately configured billing account and available funds.

API costs depend on the selected model and the number of requests.

The `OPENAI_MODEL` environment variable determines which model is used for analysis.

For example:

```powershell
$env:OPENAI_MODEL = "your-supported-model"
```

Use a vision-capable model supported by the application.

## 6. Application Configuration

The application behavior is controlled through `config.json`.

The configuration file allows users to change the analysis instructions and application settings without modifying the source code.

### Configuration fields

| Field | Description |
|---|---|
| `prompt` | Instructions defining what the AI model should do with the captured screenshot. |
| `viewport_path` | Path where the captured screenshot is saved. This location can be customized. |
| `vision_client` | Selects the vision client: `manual`, `mock`, or `openai`. |
| `hotkey` | Configurable keyboard shortcut used to start an analysis. |
| `exit_hotkey` | Configurable keyboard shortcut used to terminate the application from the console. |

### Configurable screenshot location

The `viewport_path` setting specifies where the captured Firefox viewport screenshot is saved.

For example:

```json
"viewport_path": "captures/viewport.png"
```

The path can be changed to another file location by editing `config.json`.

This allows users to choose where screenshots are stored without modifying the application source code.

### Configurable keyboard shortcuts

The application shortcuts are not hard-coded configuration values. Both shortcuts can be changed in `config.json`.

- `hotkey` specifies the shortcut used to start viewport analysis.
- `exit_hotkey` specifies the shortcut used to terminate the application.

For example:

```json
"hotkey": "ctrl+alt+f12",
"exit_hotkey": "ctrl+c"
```

These are the values used in the example configuration. Users can replace them with other supported key combinations.

The configured exit shortcut terminates the application when the PowerShell console has focus. It does not override the standard copy functionality of Ctrl+C in Firefox.

### Configurable prompts

The `prompt` field is particularly important.

It defines the purpose of the analysis and determines how the AI model should interpret the captured image.

Users can customize the prompt to adapt the application to different tasks.

For example, the agent can be configured to:

- Analyze technical interview questions.
- Answer recruitment questions.
- Explain source code displayed in the browser.
- Analyze compiler errors and diagnostic messages.
- Summarize articles.
- Translate or explain visible content.
- Analyze technical documentation.

No application source code modifications are required to change these use cases.

### Example 1: Embedded C technical interview

```json
{
    "prompt": "Analyze the attached screenshot.\n\nIt contains a technical interview question about Embedded C.\n\nRead the question and prepare a concise answer in English. The answer should take no more than 2 minutes to read.\n\nDo not translate the question. Provide a direct interview-style answer.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

### Example 2: General recruitment questions with Polish answers

```json
{
    "prompt": "Analyze the attached screenshot.\n\nIt contains an interview question.\n\nRead the question and prepare a concise answer in Polish. The answer should take no more than 2 minutes to read.\n\nDo not translate the question. Provide a direct interview-style answer.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

The prompts are written in English, but they can instruct the model to respond in any specified language.

**Important:** The `config.json` file can be freely modified. Changes to this configuration file are not considered source code modifications under the FoxAgent Shareware License.

## 7. Usage

### 7.1. Preparing Firefox

Sample HTML pages are available in:

```text
sample_questions/
```

One example is:

```text
sample_questions/embedded_c_test_02.html
```

Before starting an analysis, make sure that:

1. The Firefox window contains exactly one tab: the page being analyzed.
2. The Firefox window is fully visible on the screen.
3. No other window covers any part of the Firefox window.
4. The Firefox window is active and has keyboard focus.
5. The Firefox window retains focus throughout the entire analysis process.

**Important:**

- Press the configured analysis shortcut while the Firefox window being analyzed has keyboard focus, not while the PowerShell console has focus.
- Do not switch to another application or window during the analysis.
- Do not minimize or cover the Firefox window while the screenshot is being captured.

If multiple Firefox windows are open, activate the specific window containing the page you want to analyze before pressing the analysis shortcut.

### 7.2. Starting the application

From the project root directory, execute:

```powershell
py .\src\main.py
```

The application displays its license information and startup messages in the PowerShell console.

### 7.3. Starting an analysis

Press the keyboard shortcut configured in the `hotkey` field of `config.json`.

The example configuration uses:

```text
Ctrl + Alt + F12
```

The application will:

1. Identify the active Firefox window.
2. Determine the browser viewport.
3. Capture the visible viewport.
4. Save the screenshot to the location specified by `viewport_path`.
5. Send the screenshot to the configured vision client.
6. Display the resulting response in the console.

### 7.4. Multiple analyses

You can press the configured analysis shortcut multiple times during a single application session to analyze the current Firefox viewport again.

Each request captures the current viewport and sends it to the configured AI model.

Analyses are executed sequentially.

The application does not execute multiple analysis requests concurrently.

If a previous analysis is still running, another press of the analysis shortcut is ignored and the following message is displayed:

```text
Analysis already running. Hotkey ignored.
```

Once the previous analysis finishes, the shortcut can be used again.

### 7.5. Keyboard shortcuts

Keyboard shortcuts are configurable through `config.json`.

| Configuration field | Default example | Action |
|---|---|---|
| `hotkey` | `Ctrl+Alt+F12` | Start a new viewport analysis. |
| `exit_hotkey` | `Ctrl+C` | Terminate the application. |

The values shown above are examples from the supplied configuration. They are not fixed application shortcuts.

**Important:** The configured exit shortcut terminates the application when the PowerShell console has focus. Ctrl+C retains its standard copy functionality in Firefox.

## 8. Sample Questions

The `sample_questions/` directory contains example HTML pages intended to demonstrate and test the application's capabilities.

These pages can be opened in Firefox and analyzed using the configured AI prompt.

Example:

```text
sample_questions/
    embedded_c_test_02.html
```

The examples are not limited to Embedded C. Any content that can be displayed clearly in the Firefox viewport can potentially be analyzed.

## 9. Error Handling and Troubleshooting

The application includes error handling for common operational problems.

The following table describes some typical issues.

| Problem | Possible cause | Suggested solution |
|---|---|---|
| `OPENAI_API_KEY is not set` | Missing API key environment variable. | Configure `OPENAI_API_KEY` in PowerShell. |
| `401 Incorrect API key` | Invalid, expired, or incorrect API key. | Generate a new API key and update the environment variable. |
| No analysis response | Configuration problem or API communication failure. | Check the environment variables, API configuration, and network connection. |
| Firefox window not found | Firefox is not running or its window cannot be detected. | Start Firefox and try again. |
| Unable to determine viewport | The Firefox window geometry could not be determined. | Check the Firefox window state and visibility. |
| Invalid configuration | Incorrect or missing values in `config.json`. | Check the JSON syntax and configuration fields. |
| `Analysis already running. Hotkey ignored.` | A previous analysis request has not finished. | Wait until the current analysis completes. |

Never include actual API keys in diagnostic logs, screenshots, or publicly shared reports.

## 10. Architecture

The application follows a modular architecture in which individual components have clearly separated responsibilities.

### Processing flow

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
Console output
```

### Component responsibilities

| Component | Responsibility |
|---|---|
| `HotkeyListener` | Detects configured keyboard shortcuts. |
| `FirefoxDetector` | Identifies Firefox windows. |
| `FirefoxViewport` | Determines the Firefox viewport geometry. |
| `ScreenCapture` | Captures the specified screen region. |
| `VisionClient` | Defines the abstract interface for image analysis. |
| `ManualVisionClient` | Provides a manual analysis implementation. |
| `MockVisionClient` | Simulates responses for testing. |
| `OpenAIVisionClient` | Communicates with OpenAI API. |

### Extensibility

`VisionClient` is an abstract interface.

This design allows additional vision clients or custom analysis implementations to be introduced without redesigning the remaining application components.

## 11. Running Tests

The project includes unit tests for individual application components and integration tests for the OpenAI client.

Tests are executed using the global Python installation.

To run the complete test suite from the project root directory:

```powershell
py -m unittest discover -s tests -v
```

The `-v` option enables verbose output, displaying individual test results.

The global Python environment must have the required dependencies installed.

## 12. Limitations

The application has several important operational limitations.

### Screenshot-based analysis

The agent captures the visible screen content rather than retrieving the page content directly from Firefox.

It does not:

- Read the HTML source of a page.
- Access the browser DOM.
- Retrieve hidden page elements.
- Automatically scroll through a page.
- Analyze content outside the captured viewport.

### Window visibility requirements

The entire Firefox window containing the analyzed page must be visible.

No other window may cover it, even partially.

The application analyzes the captured screen region, not an isolated browser document.

### Image readability

Analysis quality depends on several factors:

- Screen resolution.
- Text size.
- Image quality.
- Content visibility.
- Contrast and readability.

Content that is too small, obscured, or outside the visible viewport may not be interpreted correctly.

### AI response limitations

AI-generated responses may contain errors or inaccuracies.

Users should independently verify important technical information and should not treat AI-generated content as a guaranteed source of truth.

## 13. Privacy and Security

### Screenshot storage

The application saves captured screenshots locally.

The default location is specified in `config.json`:

```json
"viewport_path": "captures/viewport.png"
```

The `viewport_path` setting can be changed to specify a different screenshot location.

The screenshot may contain any information visible in the Firefox viewport.

Users should verify that the screen does not contain sensitive or confidential information before starting an analysis.

### OpenAI API data transmission

When using the `openai` vision client, the captured screenshot is transmitted to OpenAI API for analysis.

This means that information visible in the screenshot may be shared with an external service.

Users should review the applicable OpenAI API data usage and privacy policies before using the application with confidential information.

### API key security

The OpenAI API key must be stored in an environment variable.

Never commit API keys to the repository or include them in configuration files.

### Repository hygiene

Before publishing the repository, ensure that it does not contain:

- Real API keys.
- Private screenshots.
- Sensitive configuration data.
- Personal or confidential information.

The `captures/` directory is intended for locally stored screenshots and should not contain private images in public repository commits.

## 14. License

Firefox AI Agent is distributed under the **FoxAgent Shareware License, Version 1.0**.

The Program is NOT freeware.

The right to install and use the Program requires a one-time license fee of at least USD 1.00 per user per workstation.

Each individual user account for which the Program is installed requires a separate license fee.

Each physical computer and each virtual machine is considered a separate workstation.

Redistribution of the original, unmodified version of the Program is permitted without payment or prior authorization from the Author.

Modification of the source code requires the Author's prior explicit written consent and payment of a separately agreed license fee.

Modifying `config.json` is expressly permitted without additional consent or payment.

The complete license terms are available in:

```text
LICENSE.md
```

### Author

**Grzegorz Dymek – GJP.data**

Email: g_dymek@o2.pl

PayPal: https://paypal.me/foxagentai

---

**Firefox AI Agent – AI-powered browser viewport analyzer**

**FoxAgent Shareware License – Version 1.0**