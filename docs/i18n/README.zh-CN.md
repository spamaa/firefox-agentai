# Firefox AI Agent
### 基于人工智能的浏览器视口分析工具

<p align="center">
  🌐 <strong>语言</strong>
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
  <strong>简体中文</strong> |
  <a href="README.zh-TW.md">繁體中文</a>
</p>

---

这是一个基于 Python 开发的轻量级 AI 智能体，能够捕获 Firefox 浏览器的视口（屏幕上可见的网页区域），并利用 OpenAI 的视觉分析能力分析屏幕内容，提供符合上下文的回答。

该应用程序允许用户通过按下可配置的键盘快捷键来分析浏览器中可见的内容。应用程序的行为由可自定义的提示词（Prompt）控制，因此无需修改应用程序代码即可将其用于多种不同的场景。

该项目以 **foxagent** 的名称发布。

---

## 1. 简介

Firefox AI Agent 是一款将屏幕截图功能与基于人工智能的图像分析功能相结合的桌面应用程序。

该应用程序不会直接与浏览器内部的页面结构进行交互，而是捕获当前可见的 Firefox 窗口，并将生成的屏幕截图发送至可配置的视觉分析客户端。

AI 模型会根据 `config.json` 中定义的指令分析屏幕截图。

该应用程序是一款基于人工智能的分析工具，而不是自主运行的浏览器自动化系统。

它不会自主浏览网站、点击页面元素、填写表单或执行浏览器操作。

## 2. 功能特性

- 捕获 Firefox 浏览器的可见视口。
- 利用 OpenAI 的视觉分析能力分析屏幕截图。
- 无需修改应用程序代码即可配置 AI 提示词。
- 可配置的屏幕截图存储路径。
- 可配置的键盘快捷键。
- 三种视觉分析客户端实现：OpenAI、Mock 和 Manual。
- 支持在同一次应用程序会话中连续执行多次分析。
- 防止多个分析请求并发执行。
- 在本地存储屏幕截图。
- 基于抽象接口 VisionClient 的模块化架构。
- 单元测试和集成测试。

### 支持的视觉分析客户端

| 客户端 | 说明 |
|---|---|
| `openai` | 使用 OpenAI API 执行实际的图像分析。 |
| `mock` | 模拟 AI 响应，用于测试应用程序。 |
| `manual` | 提供扩展点，允许用户自行实现自定义分析功能。 |

## 3. 系统要求

### 支持的平台

- 操作系统：Windows 10 / Windows 11。
- 浏览器：Mozilla Firefox。
- Python：3.12 或更高版本。
- PowerShell：安装和运行应用程序所必需的工具。

目前，该应用程序仅支持 Windows 和 Mozilla Firefox。

### 安装 Python

1. 从官方网站下载 Python 安装程序：

   https://www.python.org/downloads/windows/

2. 运行安装程序。
3. 启用将 Python 添加到 PATH 环境变量的选项。
4. 确保已安装 Python Launcher。
5. 在 PowerShell 中验证安装结果：

```powershell
py --version
```

该命令应显示 Python 3.12 或更高版本。

## 4. 安装

### 4.1. 克隆代码仓库

```powershell
git clone https://github.com/spamaa/firefox-agentai.git
cd firefox-agentai
```

### 4.2. 安装依赖项

该应用程序使用全局安装的 Python，无需虚拟环境。

项目依赖项列在 `requirements.txt` 文件中。

使用以下命令安装依赖项：

```powershell
py -m pip install -r requirements.txt
```

所需的 Python 软件包如下：

- `pywin32`
- `mss`
- `Pillow`
- `psutil`
- `pywinauto`
- `openai`

如果缺少必要的库，请使用全局 Python 包管理器进行安装：

```powershell
py -m pip install package_name
```

**重要提示：** 上述命令会将软件包安装到全局 Python 环境中，而不是虚拟环境中。

## 5. OpenAI 配置

要使用 OpenAI 视觉分析客户端，您需要一个 OpenAI API 密钥。

### 5.1. 获取 API 密钥

1. 打开 OpenAI API 平台：

   https://platform.openai.com/

2. 登录您的账户。
3. 进入“API Keys”页面。
4. 创建一个新的 API 密钥。
5. 复制该密钥并将其保存在安全的位置。

### 5.2. 配置 API 密钥

应用程序从环境变量 `OPENAI_API_KEY` 中读取 API 密钥。

仅为当前 PowerShell 会话设置环境变量：

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

为您的 Windows 用户账户永久设置该环境变量：

```powershell
setx OPENAI_API_KEY "your-api-key"
```

执行 `setx` 命令后，请打开一个新的 PowerShell 窗口。

**安全警告：**

- 切勿将真实的 API 密钥写入 `config.json`。
- 切勿将 API 密钥提交到 GitHub。
- 切勿公开分享您的 API 密钥。
- 请勿在屏幕截图或文档中包含真实的 API 密钥。

### 5.3. API 计费与模型选择

订阅 ChatGPT 并不意味着自动获得 OpenAI API 的使用权限或额度。

API 访问权限和费用结算与 ChatGPT 订阅分开管理。

使用 API 可能需要正确配置计费账户，并确保账户中有足够的可用余额。

API 使用费用取决于所选模型和请求次数。

环境变量 `OPENAI_MODEL` 决定用于分析的模型。

例如：

```powershell
$env:OPENAI_MODEL = "your-supported-model"
```

请使用应用程序支持且具备视觉分析能力的模型。

## 6. 应用程序配置

应用程序的行为通过 `config.json` 进行控制。

配置文件允许用户在不修改源代码的情况下更改分析指令和应用程序设置。

### 配置字段

| 字段 | 说明 |
|---|---|
| `prompt` | 定义 AI 模型应如何处理所捕获的屏幕截图的指令。 |
| `viewport_path` | 屏幕截图的保存路径。该位置可以自定义。 |
| `vision_client` | 选择视觉分析客户端：`manual`、`mock` 或 `openai`。 |
| `hotkey` | 用于启动分析的可配置键盘快捷键。 |
| `exit_hotkey` | 用于从控制台退出应用程序的可配置键盘快捷键。 |

### 可配置的屏幕截图保存位置

`viewport_path` 设置指定 Firefox 视口截图的保存位置。

例如：

```json
"viewport_path": "captures/viewport.png"
```

可以通过编辑 `config.json` 将路径更改为其他文件位置。

这样，用户无需修改应用程序源代码即可选择屏幕截图的保存位置。

### 可配置的键盘快捷键

应用程序的键盘快捷键并未硬编码在源代码中。两个快捷键均可在 `config.json` 中进行修改。

- `hotkey` 指定用于启动浏览器视口分析的快捷键。
- `exit_hotkey` 指定用于退出应用程序的快捷键。

例如：

```json
"hotkey": "ctrl+alt+f12",
"exit_hotkey": "ctrl+c"
```

以上是示例配置中使用的值。用户可以将其替换为其他受支持的按键组合。

当 PowerShell 控制台获得焦点时，配置的退出快捷键将终止应用程序。该快捷键不会覆盖 Firefox 中 Ctrl+C 的标准复制功能。

### 可配置的提示词

`prompt` 字段尤为重要。

它定义分析的目的，并决定 AI 模型应如何理解所捕获的图像。

用户可以自定义提示词，使应用程序适用于不同的任务。

例如，可以将智能体配置为执行以下任务：

- 分析技术面试问题。
- 回答招聘面试问题。
- 解释浏览器中显示的源代码。
- 分析编译器错误和诊断消息。
- 总结文章。
- 翻译或解释可见内容。
- 分析技术文档。

针对这些不同的使用场景，无需修改应用程序源代码。

### 示例 1：嵌入式 C（Embedded C）技术面试

```json
{
    "prompt": "请分析所附的屏幕截图。\n\n截图中包含一道关于嵌入式 C（Embedded C）的技术面试题。\n\n请阅读问题，并用英语准备一份简明扼要的回答。回答的阅读时间不得超过 2 分钟。\n\n请勿翻译问题。请以实际面试时的回答方式直接作答。",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

### 示例 2：一般招聘面试问题，使用波兰语回答

```json
{
    "prompt": "请分析所附的屏幕截图。\n\n截图中包含一道招聘面试题。\n\n请阅读问题，并用波兰语准备一份简明扼要的回答。回答的阅读时间不得超过 2 分钟。\n\n请勿翻译问题。请以实际面试时的回答方式直接作答。",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

以上提示词使用简体中文编写，但可以指示模型使用任意指定的语言进行回答。

**重要提示：** 用户可以自由修改 `config.json` 文件。根据 FoxAgent Shareware License 的规定，对此配置文件的修改不视为对源代码的修改。

## 7. 使用方法

### 7.1. 准备 Firefox

示例 HTML 页面位于以下目录中：

```text
sample_questions/
```

其中一个示例为：

```text
sample_questions/embedded_c_test_02.html
```

在开始分析之前，请确保满足以下条件：

1. Firefox 窗口中只有一个标签页，即需要分析的页面。
2. Firefox 窗口在屏幕上完全可见。
3. 没有其他窗口遮挡 Firefox 窗口的任何部分。
4. Firefox 窗口处于活动状态，并拥有键盘焦点。
5. 在整个分析过程中，Firefox 窗口始终保持焦点。

**重要提示：**

- 请在需要分析的 Firefox 窗口拥有键盘焦点时按下配置的分析快捷键，而不是在 PowerShell 控制台拥有焦点时按下。
- 分析过程中请勿切换到其他应用程序或窗口。
- 在截取屏幕图像时，请勿最小化或遮挡 Firefox 窗口。

如果打开了多个 Firefox 窗口，请在按下分析快捷键之前激活包含目标页面的窗口。

### 7.2. 启动应用程序

在项目根目录中执行以下命令：

```powershell
py .\src\main.py
```

应用程序将在 PowerShell 控制台中显示许可证信息和启动消息。

### 7.3. 启动分析

按下 `config.json` 文件中 `hotkey` 字段所配置的键盘快捷键。

示例配置使用以下快捷键：

```text
Ctrl + Alt + F12
```

应用程序将执行以下操作：

1. 识别当前活动的 Firefox 窗口。
2. 确定浏览器视口的位置和大小。
3. 捕获当前可见的视口。
4. 将屏幕截图保存到 `viewport_path` 指定的位置。
5. 将屏幕截图发送至配置的视觉分析客户端。
6. 在控制台中显示返回的回答。

### 7.4. 多次分析

在同一次应用程序会话中，您可以多次按下配置的分析快捷键，重新分析 Firefox 当前可见的视口。

每次请求都会捕获当前视口，并将其发送至配置的 AI 模型。

所有分析均按顺序执行。

应用程序不会同时执行多个分析请求。

如果上一次分析仍在进行中，再次按下分析快捷键的操作将被忽略，并显示以下消息：

```text
Analysis already running. Hotkey ignored.
```

上一次分析完成后，即可再次使用该快捷键。

### 7.5. 键盘快捷键

键盘快捷键可以通过 `config.json` 进行配置。

| 配置字段 | 示例值 | 操作 |
|---|---|---|
| `hotkey` | `Ctrl+Alt+F12` | 启动新的浏览器视口分析。 |
| `exit_hotkey` | `Ctrl+C` | 退出应用程序。 |

以上显示的值来自随附的示例配置，并不是应用程序固定的快捷键。

**重要提示：** 当 PowerShell 控制台拥有焦点时，配置的退出快捷键将终止应用程序。在 Firefox 中，Ctrl+C 仍保留其标准复制功能。

## 8. 示例问题

`sample_questions/` 目录包含用于演示和测试应用程序功能的示例 HTML 页面。

这些页面可以在 Firefox 中打开，并使用配置的 AI 提示词进行分析。

示例：

```text
sample_questions/
    embedded_c_test_02.html
```

示例不限于嵌入式 C。原则上，任何能够在 Firefox 视口中清晰显示的内容都有可能被分析。

## 9. 错误处理与故障排除

应用程序包含针对常见运行问题的错误处理机制。

下表列出了一些典型问题。

| 问题 | 可能原因 | 建议解决方案 |
|---|---|---|
| `OPENAI_API_KEY is not set` | 未设置 API 密钥环境变量。 | 在 PowerShell 中配置 `OPENAI_API_KEY`。 |
| `401 Incorrect API key` | API 密钥无效、已过期或不正确。 | 生成新的 API 密钥并更新环境变量。 |
| 未收到分析响应 | 配置问题或 API 通信失败。 | 检查环境变量、API 配置和网络连接。 |
| 未找到 Firefox 窗口 | Firefox 未运行或无法检测到其窗口。 | 启动 Firefox 并重试。 |
| 无法确定浏览器视口 | 无法确定 Firefox 窗口的位置和大小。 | 检查 Firefox 窗口的状态和可见性。 |
| 配置无效 | `config.json` 中的值不正确或缺失。 | 检查 JSON 语法和配置字段。 |
| `Analysis already running. Hotkey ignored.` | 上一次分析请求尚未完成。 | 等待当前分析完成。 |

切勿在诊断日志、屏幕截图或公开分享的报告中包含真实的 API 密钥。

## 10. 架构

应用程序采用模块化架构，各个组件的职责明确分离。

### 处理流程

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
控制台输出
```

### 组件职责

| 组件 | 职责 |
|---|---|
| `HotkeyListener` | 检测配置的键盘快捷键。 |
| `FirefoxDetector` | 识别 Firefox 窗口。 |
| `FirefoxViewport` | 确定 Firefox 视口的位置和大小。 |
| `ScreenCapture` | 捕获指定的屏幕区域。 |
| `VisionClient` | 定义图像分析的抽象接口。 |
| `ManualVisionClient` | 提供手动分析功能的实现。 |
| `MockVisionClient` | 模拟响应，用于测试。 |
| `OpenAIVisionClient` | 与 OpenAI API 进行通信。 |

### 可扩展性

`VisionClient` 是一个抽象接口。

这种设计允许在无需重新设计应用程序其他组件的情况下，添加新的视觉分析客户端或自定义分析功能的实现。

## 11. 运行测试

该项目包含针对应用程序各个组件的单元测试，以及针对 OpenAI 客户端的集成测试。

测试使用全局安装的 Python 执行。

要从项目根目录运行完整的测试套件，请执行以下命令：

```powershell
py -m unittest discover -s tests -v
```

`-v` 选项用于启用详细输出，以显示每个测试的结果。

全局 Python 环境中必须安装所有必要的依赖项。

## 12. 限制

该应用程序在运行过程中存在一些重要限制。

### 基于屏幕截图的分析

智能体捕获屏幕上可见的内容，而不是直接从 Firefox 获取网页内容。

它不会执行以下操作：

- 读取网页的 HTML 源代码。
- 访问浏览器的 DOM。
- 获取隐藏的页面元素。
- 自动滚动网页。
- 分析所捕获视口范围之外的内容。

### 窗口可见性要求

包含待分析页面的整个 Firefox 窗口必须完全可见。

任何其他窗口都不得遮挡该窗口，即使是部分遮挡也不允许。

应用程序分析的是所捕获的屏幕区域，而不是单独提取的浏览器文档。

### 图像可读性

分析质量取决于多个因素：

- 屏幕分辨率。
- 文字大小。
- 图像质量。
- 内容可见性。
- 对比度和可读性。

过小、被遮挡或位于可见视口之外的内容可能无法被正确识别和理解。

### AI 回答的局限性

AI 生成的回答可能包含错误或不准确的信息。

用户应独立验证重要的技术信息，不应将 AI 生成的内容视为准确性有保证的信息来源。

## 13. 隐私与安全

### 屏幕截图存储

应用程序会将捕获的屏幕截图保存在本地。

默认保存位置在 `config.json` 中指定：

```json
"viewport_path": "captures/viewport.png"
```

可以修改 `viewport_path` 设置，以指定其他屏幕截图保存位置。

屏幕截图可能包含 Firefox 视口中显示的任何信息。

在开始分析之前，用户应确认屏幕上没有显示敏感信息或机密信息。

### 向 OpenAI API 传输数据

使用 `openai` 视觉分析客户端时，捕获的屏幕截图将被发送至 OpenAI API 进行分析。

这意味着屏幕截图中可见的信息可能会与外部服务共享。

在使用该应用程序处理机密信息之前，用户应查阅适用的 OpenAI API 数据使用政策和隐私政策。

### API 密钥安全

OpenAI API 密钥必须存储在环境变量中。

切勿将 API 密钥提交到代码仓库，也不要将其包含在配置文件中。

### 代码仓库管理最佳实践

在公开发布代码仓库之前，请确保其中不包含以下内容：

- 真实的 API 密钥。
- 私人屏幕截图。
- 敏感的配置数据。
- 个人信息或机密信息。

`captures/` 目录用于在本地存储屏幕截图。在向公共代码仓库提交更改时，不应包含该目录中的私人图像。

## 14. 许可证

Firefox AI Agent 根据 **FoxAgent Shareware License（FoxAgent 共享软件许可证）1.0 版**进行分发。

本程序不是免费软件（Freeware）。

获得安装和使用本程序的权利，需要为每位用户在每台工作站上一次性支付至少 1.00 美元（USD）的许可证费用。

为其安装本程序的每个独立用户账户均需单独支付许可证费用。

每台物理计算机和每台虚拟机均被视为独立的工作站。

允许重新分发本程序未经修改的原始版本，无需支付费用，也无需事先获得作者的授权。

修改源代码必须事先获得作者明确的书面同意，并支付另行协商确定的许可证费用。

明确允许修改 `config.json` 文件，无需额外获得授权或支付费用。

完整的许可证条款请参阅以下文件：

```text
LICENSE.md
```

### 作者

**Grzegorz Dymek – GJP.data**

电子邮件：g_dymek@o2.pl

PayPal：https://paypal.me/foxagentai

---

**Firefox AI Agent – 基于人工智能的浏览器视口分析工具**

**FoxAgent Shareware License – 1.0 版**