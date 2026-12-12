# Firefox AI Agent
### 基於人工智慧的瀏覽器檢視區分析工具

<p align="center">
  🌐 <strong>語言</strong>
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
  <a href="README.sv.md">Svenska</a> |
  <a href="README.tr.md">Türkçe</a> |
  <a href="README.uk.md">Українська</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <strong>繁體中文</strong>
</p>

---

這是一款以 Python 開發的輕量級 AI 代理程式，能夠擷取 Firefox 瀏覽器的檢視區（Viewport，即螢幕上可見的網頁區域），並運用 OpenAI 的視覺分析功能來分析螢幕內容，提供符合情境的回答。

此應用程式允許使用者透過按下可自訂的鍵盤快速鍵來分析瀏覽器中可見的內容。應用程式的行為由可自訂的提示詞（Prompt）控制，因此無須修改應用程式碼，即可將其用於各種不同的用途。

本專案以 **foxagent** 的名稱發布。

---

## 1. 簡介

Firefox AI Agent 是一款結合螢幕擷取功能與人工智慧影像分析功能的桌面應用程式。

此應用程式不會直接與瀏覽器內部的網頁結構互動，而是擷取目前可見的 Firefox 視窗，並將產生的螢幕截圖傳送至可設定的視覺分析用戶端。

AI 模型會根據 `config.json` 中定義的指示分析螢幕截圖。

此應用程式是一款基於人工智慧的分析工具，而不是自主運作的瀏覽器自動化系統。

它不會自主瀏覽網站、點選網頁元素、填寫表單或執行瀏覽器操作。

## 2. 功能特色

- 擷取 Firefox 瀏覽器的可見檢視區。
- 運用 OpenAI 的視覺分析功能來分析螢幕截圖。
- 無須修改應用程式碼即可設定 AI 提示詞。
- 可自訂的螢幕截圖儲存路徑。
- 可自訂的鍵盤快速鍵。
- 三種視覺分析用戶端實作：OpenAI、Mock 和 Manual。
- 支援在同一次應用程式工作階段中依序執行多次分析。
- 防止多個分析請求同時執行。
- 在本機儲存螢幕截圖。
- 以抽象介面 VisionClient 為基礎的模組化架構。
- 單元測試與整合測試。

### 支援的視覺分析用戶端

| 用戶端 | 說明 |
|---|---|
| `openai` | 使用 OpenAI API 執行實際的影像分析。 |
| `mock` | 模擬 AI 回應，用於測試應用程式。 |
| `manual` | 提供擴充點，讓使用者自行實作自訂的分析功能。 |

## 3. 系統需求

### 支援的平台

- 作業系統：Windows 10 / Windows 11。
- 瀏覽器：Mozilla Firefox。
- Python：3.12 或更新版本。
- PowerShell：安裝及執行應用程式所需的工具。

目前，此應用程式僅支援 Windows 和 Mozilla Firefox。

### 安裝 Python

1. 從官方網站下載 Python 安裝程式：

   https://www.python.org/downloads/windows/

2. 執行安裝程式。
3. 啟用將 Python 新增至 PATH 環境變數的選項。
4. 確認已安裝 Python Launcher。
5. 在 PowerShell 中驗證安裝結果：

```powershell
py --version
```

此指令應顯示 Python 3.12 或更新版本。

## 4. 安裝

### 4.1. 複製程式碼儲存庫

```powershell
git clone https://github.com/spamaa/firefox-agentai.git
cd firefox-agentai
```

### 4.2. 安裝相依套件

此應用程式使用全域安裝的 Python，無須建立虛擬環境。

專案所需的相依套件列於 `requirements.txt` 檔案中。

請使用以下指令安裝：

```powershell
py -m pip install -r requirements.txt
```

所需的 Python 套件如下：

- `pywin32`
- `mss`
- `Pillow`
- `psutil`
- `pywinauto`
- `openai`

如果缺少必要的程式庫，請使用全域 Python 套件管理工具進行安裝：

```powershell
py -m pip install package_name
```

**重要事項：** 上述指令會將套件安裝至全域 Python 環境，而不是虛擬環境。

## 5. OpenAI 設定

若要使用 OpenAI 視覺分析用戶端，您需要一組 OpenAI API 金鑰。

### 5.1. 取得 API 金鑰

1. 開啟 OpenAI API 平台：

   https://platform.openai.com/

2. 登入您的帳戶。
3. 前往「API Keys」頁面。
4. 建立一組新的 API 金鑰。
5. 複製金鑰並將其儲存在安全的位置。

### 5.2. 設定 API 金鑰

應用程式會從環境變數 `OPENAI_API_KEY` 讀取 API 金鑰。

僅為目前的 PowerShell 工作階段設定環境變數：

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

若要為您的 Windows 使用者帳戶永久設定此環境變數：

```powershell
setx OPENAI_API_KEY "your-api-key"
```

執行 `setx` 指令後，請開啟新的 PowerShell 視窗。

**安全性警告：**

- 切勿將實際的 API 金鑰寫入 `config.json`。
- 切勿將 API 金鑰提交至 GitHub。
- 切勿公開分享您的 API 金鑰。
- 請勿在螢幕截圖或文件中包含實際的 API 金鑰。

### 5.3. API 計費與模型選擇

訂閱 ChatGPT 並不代表自動包含 OpenAI API 的使用權限或額度。

API 存取權限與費用結算均與 ChatGPT 訂閱分開管理。

使用 API 可能需要正確設定計費帳戶，並確保帳戶中有足夠的可用餘額。

API 使用費用取決於所選模型及請求次數。

環境變數 `OPENAI_MODEL` 決定分析時所使用的模型。

例如：

```powershell
$env:OPENAI_MODEL = "your-supported-model"
```

請使用應用程式支援且具備視覺分析能力的模型。

## 6. 應用程式設定

應用程式的行為透過 `config.json` 控制。

設定檔允許使用者在不修改原始碼的情況下變更分析指示及應用程式設定。

### 設定欄位

| 欄位 | 說明 |
|---|---|
| `prompt` | 定義 AI 模型應如何處理所擷取螢幕截圖的指示。 |
| `viewport_path` | 螢幕截圖的儲存路徑。此位置可以自訂。 |
| `vision_client` | 選擇視覺分析用戶端：`manual`、`mock` 或 `openai`。 |
| `hotkey` | 用於啟動分析的可自訂鍵盤快速鍵。 |
| `exit_hotkey` | 用於從主控台結束應用程式的可自訂鍵盤快速鍵。 |

### 可自訂的螢幕截圖儲存位置

`viewport_path` 設定指定 Firefox 檢視區螢幕截圖的儲存位置。

例如：

```json
"viewport_path": "captures/viewport.png"
```

您可以編輯 `config.json`，將路徑變更為其他檔案位置。

如此一來，使用者無須修改應用程式的原始碼，即可選擇螢幕截圖的儲存位置。

### 可自訂的鍵盤快速鍵

應用程式的鍵盤快速鍵並未寫死在原始碼中。兩組快速鍵均可在 `config.json` 中進行修改。

- `hotkey` 指定用於啟動瀏覽器檢視區分析的快速鍵。
- `exit_hotkey` 指定用於結束應用程式的快速鍵。

例如：

```json
"hotkey": "ctrl+alt+f12",
"exit_hotkey": "ctrl+c"
```

以上是範例設定中使用的值。使用者可以將其替換為其他支援的按鍵組合。

當 PowerShell 主控台取得焦點時，設定的結束快速鍵會終止應用程式。此快速鍵不會影響 Firefox 中 Ctrl+C 的標準複製功能。

### 可自訂的提示詞

`prompt` 欄位特別重要。

它定義分析的目的，並決定 AI 模型應如何解讀所擷取的影像。

使用者可以自訂提示詞，讓應用程式適用於不同的工作。

例如，可以將 AI 代理程式設定為執行以下工作：

- 分析技術面試問題。
- 回答求職面試問題。
- 解釋瀏覽器中顯示的原始碼。
- 分析編譯器錯誤及診斷訊息。
- 摘要文章內容。
- 翻譯或解釋可見的內容。
- 分析技術文件。

若要將應用程式用於上述不同的使用情境，無須修改應用程式的原始碼。

### 範例 1：嵌入式 C（Embedded C）技術面試

```json
{
    "prompt": "請分析隨附的螢幕截圖。\n\n截圖中包含一道關於嵌入式 C（Embedded C）的技術面試題。\n\n請閱讀問題，並以英文準備一份簡明扼要的回答。閱讀該回答所需的時間不得超過 2 分鐘。\n\n請勿翻譯問題。請以實際面試時的回答方式直接作答。",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

### 範例 2：一般求職面試問題，以波蘭文回答

```json
{
    "prompt": "請分析隨附的螢幕截圖。\n\n截圖中包含一道求職面試題。\n\n請閱讀問題，並以波蘭文準備一份簡明扼要的回答。閱讀該回答所需的時間不得超過 2 分鐘。\n\n請勿翻譯問題。請以實際面試時的回答方式直接作答。",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

以上提示詞以繁體中文撰寫，但可以指示模型使用任何指定的語言回答。

**重要事項：** 使用者可以自由修改 `config.json` 檔案。根據 FoxAgent Shareware License 的規定，對此設定檔的修改不視為對原始碼的修改。

## 7. 使用方式

### 7.1. 準備 Firefox

範例 HTML 網頁位於以下目錄：

```text
sample_questions/
```

其中一個範例如下：

```text
sample_questions/embedded_c_test_02.html
```

在開始分析之前，請確認符合以下條件：

1. Firefox 視窗中只有一個分頁，即需要分析的網頁。
2. 整個 Firefox 視窗在螢幕上完全可見。
3. 沒有其他視窗遮住 Firefox 視窗的任何部分。
4. Firefox 視窗處於作用中狀態，並具有鍵盤焦點。
5. 在整個分析過程中，Firefox 視窗始終保持焦點。

**重要事項：**

- 請在需要分析的 Firefox 視窗具有鍵盤焦點時按下設定的分析快速鍵，而不是在 PowerShell 主控台具有焦點時按下。
- 分析過程中請勿切換至其他應用程式或視窗。
- 擷取螢幕畫面時，請勿將 Firefox 視窗最小化或以其他視窗遮住它。

如果開啟了多個 Firefox 視窗，請在按下分析快速鍵之前，先啟用包含目標網頁的視窗。

### 7.2. 啟動應用程式

在專案根目錄中執行以下指令：

```powershell
py .\src\main.py
```

應用程式會在 PowerShell 主控台中顯示授權資訊及啟動訊息。

### 7.3. 啟動分析

按下 `config.json` 檔案中 `hotkey` 欄位所設定的鍵盤快速鍵。

範例設定使用以下快速鍵：

```text
Ctrl + Alt + F12
```

應用程式將執行以下操作：

1. 識別目前作用中的 Firefox 視窗。
2. 確定瀏覽器檢視區的位置及大小。
3. 擷取目前可見的檢視區。
4. 將螢幕截圖儲存至 `viewport_path` 指定的位置。
5. 將螢幕截圖傳送至設定的視覺分析用戶端。
6. 在主控台中顯示收到的回答。

### 7.4. 執行多次分析

在同一次應用程式工作階段中，您可以多次按下設定的分析快速鍵，重新分析 Firefox 目前可見的檢視區。

每次請求都會擷取目前的檢視區，並將其傳送至設定的 AI 模型。

所有分析均依序執行。

應用程式不會同時執行多個分析請求。

如果上一次分析仍在進行中，再次按下分析快速鍵的操作將會被忽略，並顯示以下訊息：

```text
Analysis already running. Hotkey ignored.
```

上一次分析完成後，即可再次使用該快速鍵。

### 7.5. 鍵盤快速鍵

鍵盤快速鍵可以透過 `config.json` 進行設定。

| 設定欄位 | 範例值 | 動作 |
|---|---|---|
| `hotkey` | `Ctrl+Alt+F12` | 啟動新的瀏覽器檢視區分析。 |
| `exit_hotkey` | `Ctrl+C` | 結束應用程式。 |

上述數值來自隨附的範例設定，並不是應用程式的固定快速鍵。

**重要事項：** 當 PowerShell 主控台具有焦點時，設定的結束快速鍵會終止應用程式。在 Firefox 中，Ctrl+C 仍會保留其標準複製功能。

## 8. 範例問題

`sample_questions/` 目錄包含用於示範及測試應用程式功能的範例 HTML 網頁。

這些網頁可以在 Firefox 中開啟，並使用設定的 AI 提示詞進行分析。

範例：

```text
sample_questions/
    embedded_c_test_02.html
```

範例不限於嵌入式 C。原則上，任何能夠在 Firefox 檢視區中清楚顯示的內容都有可能被分析。

## 9. 錯誤處理與疑難排解

應用程式包含針對常見執行問題的錯誤處理機制。

下表列出了一些常見問題。

| 問題 | 可能原因 | 建議解決方式 |
|---|---|---|
| `OPENAI_API_KEY is not set` | 尚未設定 API 金鑰環境變數。 | 在 PowerShell 中設定 `OPENAI_API_KEY`。 |
| `401 Incorrect API key` | API 金鑰無效、已過期或不正確。 | 產生新的 API 金鑰並更新環境變數。 |
| 未收到分析回應 | 設定問題或 API 通訊失敗。 | 檢查環境變數、API 設定及網路連線。 |
| 找不到 Firefox 視窗 | Firefox 尚未執行，或無法偵測到其視窗。 | 啟動 Firefox 並再試一次。 |
| 無法確定瀏覽器檢視區 | 無法確定 Firefox 視窗的位置及大小。 | 檢查 Firefox 視窗的狀態及可見性。 |
| 設定無效 | `config.json` 中的值不正確或有所缺漏。 | 檢查 JSON 語法及設定欄位。 |
| `Analysis already running. Hotkey ignored.` | 上一次分析請求尚未完成。 | 等待目前的分析完成。 |

切勿在診斷記錄、螢幕截圖或公開分享的報告中包含實際的 API 金鑰。

## 10. 架構

應用程式採用模組化架構，各個元件的職責明確分離。

### 處理流程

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
主控台輸出
```

### 元件職責

| 元件 | 職責 |
|---|---|
| `HotkeyListener` | 偵測已設定的鍵盤快速鍵。 |
| `FirefoxDetector` | 識別 Firefox 視窗。 |
| `FirefoxViewport` | 確定 Firefox 檢視區的位置及大小。 |
| `ScreenCapture` | 擷取指定的螢幕區域。 |
| `VisionClient` | 定義影像分析的抽象介面。 |
| `ManualVisionClient` | 提供手動分析功能的實作。 |
| `MockVisionClient` | 模擬回應以供測試。 |
| `OpenAIVisionClient` | 與 OpenAI API 進行通訊。 |

### 可擴充性

`VisionClient` 是一個抽象介面。

此設計允許開發人員在無須重新設計應用程式其他元件的情況下，新增視覺分析用戶端或自訂的分析功能實作。

## 11. 執行測試

本專案包含針對應用程式各個元件的單元測試，以及針對 OpenAI 用戶端的整合測試。

測試使用全域安裝的 Python 執行。

若要從專案根目錄執行完整的測試套件，請執行以下指令：

```powershell
py -m unittest discover -s tests -v
```

`-v` 選項會啟用詳細輸出模式，顯示每個測試的結果。

全域 Python 環境中必須安裝所有必要的相依套件。

## 12. 限制

此應用程式在執行時有一些重要限制。

### 基於螢幕截圖的分析

AI 代理程式會擷取螢幕上可見的內容，而不是直接從 Firefox 取得網頁內容。

它不會執行以下操作：

- 讀取網頁的 HTML 原始碼。
- 存取瀏覽器的 DOM。
- 取得隱藏的網頁元素。
- 自動捲動網頁。
- 分析所擷取檢視區範圍以外的內容。

### 視窗可見性要求

包含待分析網頁的整個 Firefox 視窗必須完全可見。

其他任何視窗都不得遮住該視窗，即使只是部分遮擋也不允許。

應用程式分析的是所擷取的螢幕區域，而不是單獨擷取的瀏覽器文件。

### 影像可讀性

分析品質取決於多項因素：

- 螢幕解析度。
- 文字大小。
- 影像品質。
- 內容可見性。
- 對比度及可讀性。

過小、遭到遮擋或位於可見檢視區以外的內容可能無法被正確辨識及解讀。

### AI 回答的限制

AI 產生的回答可能包含錯誤或不準確的資訊。

使用者應自行驗證重要的技術資訊，不應將 AI 產生的內容視為正確性受到保證的資訊來源。

## 13. 隱私權與安全性

### 螢幕截圖儲存

應用程式會將擷取的螢幕截圖儲存在本機。

預設儲存位置在 `config.json` 中指定：

```json
"viewport_path": "captures/viewport.png"
```

您可以修改 `viewport_path` 設定，以指定其他螢幕截圖儲存位置。

螢幕截圖可能包含 Firefox 檢視區中顯示的任何資訊。

在開始分析之前，使用者應確認螢幕上沒有顯示敏感資訊或機密資訊。

### 將資料傳送至 OpenAI API

使用 `openai` 視覺分析用戶端時，擷取的螢幕截圖會傳送至 OpenAI API 進行分析。

這表示螢幕截圖中可見的資訊可能會與外部服務共享。

在使用此應用程式處理機密資訊之前，使用者應查閱適用的 OpenAI API 資料使用政策及隱私權政策。

### API 金鑰安全性

OpenAI API 金鑰必須儲存在環境變數中。

切勿將 API 金鑰提交至程式碼儲存庫，也不要將其包含在設定檔中。

### 程式碼儲存庫管理最佳實務

在公開發布程式碼儲存庫之前，請確認其中不包含以下內容：

- 實際的 API 金鑰。
- 私人螢幕截圖。
- 敏感的設定資料。
- 個人資訊或機密資訊。

`captures/` 目錄用於在本機儲存螢幕截圖。將變更提交至公開的程式碼儲存庫時，不應包含該目錄中的私人影像。

## 14. 授權條款

Firefox AI Agent 依據 **FoxAgent Shareware License（FoxAgent 共享軟體授權條款）第 1.0 版** 發行。

本程式並非免費軟體（Freeware）。

若要取得安裝及使用本程式的權利，必須為每位使用者在每台工作站上一次性支付至少 1.00 美元（USD）的授權費用。

每個安裝本程式的個別使用者帳戶均須支付獨立的授權費用。

每台實體電腦及每台虛擬機器均視為獨立的工作站。

允許重新散布本程式未經修改的原始版本，無須支付費用，也無須事先取得作者的授權。

修改原始碼必須事先取得作者明確的書面同意，並支付另行協議的授權費用。

明確允許修改 `config.json` 檔案，無須額外取得同意或支付費用。

完整的授權條款請參閱以下檔案：

```text
LICENSE.md
```

### 作者

**Grzegorz Dymek – GJP.data**

電子郵件：g_dymek@o2.pl

PayPal：https://paypal.me/foxagentai

---

**Firefox AI Agent – 基於人工智慧的瀏覽器檢視區分析工具**

**FoxAgent Shareware License – 第 1.0 版**