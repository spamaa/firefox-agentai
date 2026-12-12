# Firefox AI Agent
### Analisador da área visível do navegador baseado em inteligência artificial

<p align="center">
  🌐 <strong>Idiomas</strong>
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
  <strong>Português</strong> |
  <a href="README.ru.md">Русский</a> |
  <a href="README.sv.md">Svenska</a> |
  <a href="README.tr.md">Türkçe</a> |
  <a href="README.uk.md">Українська</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-TW.md">繁體中文</a>
</p>

---

Um agente de inteligência artificial leve, desenvolvido em Python, que captura a área visível (viewport) do navegador Firefox e utiliza os recursos de visão computacional da OpenAI para analisar o conteúdo exibido na tela e fornecer respostas contextualizadas.

O aplicativo permite que os usuários analisem o conteúdo visível do navegador pressionando um atalho de teclado configurável. Seu comportamento é controlado por um prompt personalizável, permitindo que seja utilizado para diferentes finalidades sem modificar o código do aplicativo.

O projeto está disponível com o nome **foxagent**.

---

## 1. Introdução

Firefox AI Agent é um aplicativo de desktop que combina funcionalidades de captura de tela com análise de imagens baseada em inteligência artificial.

O aplicativo não interage diretamente com a estrutura interna das páginas do navegador. Em vez disso, captura a janela visível do Firefox e envia a captura de tela resultante para um cliente de visão configurável.

O modelo de IA analisa a captura de tela de acordo com as instruções definidas em `config.json`.

O aplicativo é uma ferramenta de análise baseada em inteligência artificial, não um sistema autônomo de automação do navegador.

Ele não navega de forma autônoma pelos sites, não clica em elementos, não preenche formulários nem executa ações no navegador.

## 2. Funcionalidades

- Captura da área visível do navegador Firefox.
- Análise de capturas de tela utilizando os recursos de visão computacional da OpenAI.
- Prompts de IA configuráveis sem modificar o código do aplicativo.
- Caminho de armazenamento das capturas de tela configurável.
- Atalhos de teclado configuráveis.
- Três implementações do cliente de visão: OpenAI, Mock e Manual.
- Múltiplas análises sequenciais durante uma única sessão do aplicativo.
- Proteção contra a execução simultânea de solicitações de análise.
- Armazenamento local das capturas de tela.
- Arquitetura modular baseada em uma interface abstrata VisionClient.
- Testes unitários e testes de integração.

### Clientes de visão compatíveis

| Cliente | Descrição |
|---|---|
| `openai` | Realiza a análise efetiva de imagens utilizando a API da OpenAI. |
| `mock` | Simula respostas da IA para testar o aplicativo. |
| `manual` | Fornece um ponto de extensão para uma implementação de análise personalizada definida pelo usuário. |

## 3. Requisitos

### Plataformas compatíveis

- Sistema operacional: Windows 10 / Windows 11.
- Navegador: Mozilla Firefox.
- Python: versão 3.12 ou superior.
- PowerShell: necessário para a instalação e execução do aplicativo.

Atualmente, o aplicativo é compatível apenas com Windows e Mozilla Firefox.

### Instalação do Python

1. Baixe o instalador do Python no site oficial:

   https://www.python.org/downloads/windows/

2. Execute o instalador.
3. Ative a opção para adicionar o Python à variável de ambiente PATH.
4. Certifique-se de que o Python Launcher esteja instalado.
5. Verifique a instalação no PowerShell:

```powershell
py --version
```

O comando deve exibir Python 3.12 ou uma versão mais recente.

## 4. Instalação

### 4.1. Clonar o repositório

```powershell
git clone https://github.com/spamaa/firefox-agentai.git
cd firefox-agentai
```

### 4.2. Instalar as dependências

O aplicativo utiliza a instalação global do Python. Não é necessário um ambiente virtual.

As dependências do projeto estão listadas em `requirements.txt`.

Instale-as utilizando o seguinte comando:

```powershell
py -m pip install -r requirements.txt
```

Os pacotes Python necessários são:

- `pywin32`
- `mss`
- `Pillow`
- `psutil`
- `pywinauto`
- `openai`

Se alguma biblioteca necessária estiver ausente, instale-a utilizando o gerenciador global de pacotes do Python:

```powershell
py -m pip install package_name
```

**Importante:** Os comandos acima instalam os pacotes no ambiente global do Python, e não em um ambiente virtual.

## 5. Configuração da OpenAI

Para utilizar o cliente de visão da OpenAI, você precisa de uma chave de API da OpenAI.

### 5.1. Obter uma chave de API

1. Acesse a plataforma da API da OpenAI:

   https://platform.openai.com/

2. Entre na sua conta.
3. Acesse a seção "API Keys".
4. Crie uma nova chave de API.
5. Copie a chave e armazene-a em um local seguro.

### 5.2. Configurar a chave de API

O aplicativo lê a chave de API da variável de ambiente `OPENAI_API_KEY`.

Para a sessão atual do PowerShell:

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

Para configurar a variável permanentemente na sua conta de usuário do Windows:

```powershell
setx OPENAI_API_KEY "your-api-key"
```

Após utilizar `setx`, abra uma nova janela do PowerShell.

**Aviso de segurança:**

- Nunca insira sua chave de API real em `config.json`.
- Nunca inclua chaves de API em commits enviados ao GitHub.
- Nunca compartilhe publicamente sua chave de API.
- Não inclua chaves de API reais em capturas de tela ou na documentação.

### 5.3. Faturamento da API e seleção do modelo

Uma assinatura do ChatGPT não inclui automaticamente o uso da API da OpenAI.

O acesso à API e o faturamento são gerenciados separadamente das assinaturas do ChatGPT.

O uso da API pode exigir uma conta de faturamento configurada adequadamente e saldo disponível suficiente.

Os custos da API dependem do modelo selecionado e do número de solicitações.

A variável de ambiente `OPENAI_MODEL` determina qual modelo será utilizado para a análise.

Por exemplo:

```powershell
$env:OPENAI_MODEL = "your-supported-model"
```

Utilize um modelo com recursos de visão computacional compatível com o aplicativo.

## 6. Configuração do aplicativo

O comportamento do aplicativo é controlado por meio de `config.json`.

O arquivo de configuração permite que os usuários alterem as instruções de análise e as configurações do aplicativo sem modificar o código-fonte.

### Campos de configuração

| Campo | Descrição |
|---|---|
| `prompt` | Instruções que definem o que o modelo de IA deve fazer com a captura de tela obtida. |
| `viewport_path` | Caminho no qual a captura de tela é salva. Esse local pode ser personalizado. |
| `vision_client` | Seleciona o cliente de visão: `manual`, `mock` ou `openai`. |
| `hotkey` | Atalho de teclado configurável utilizado para iniciar uma análise. |
| `exit_hotkey` | Atalho de teclado configurável utilizado para encerrar o aplicativo pelo console. |

### Local de armazenamento configurável das capturas de tela

A configuração `viewport_path` especifica onde a captura de tela da área visível do Firefox será salva.

Por exemplo:

```json
"viewport_path": "captures/viewport.png"
```

O caminho pode ser alterado para outro local de armazenamento editando o arquivo `config.json`.

Isso permite que os usuários escolham onde as capturas de tela serão armazenadas sem modificar o código-fonte do aplicativo.

### Atalhos de teclado configuráveis

Os atalhos de teclado do aplicativo não são definidos de forma fixa no código-fonte. Ambos os atalhos podem ser alterados em `config.json`.

- `hotkey` especifica o atalho utilizado para iniciar a análise da área visível do navegador.
- `exit_hotkey` especifica o atalho utilizado para encerrar o aplicativo.

Por exemplo:

```json
"hotkey": "ctrl+alt+f12",
"exit_hotkey": "ctrl+c"
```

Esses são os valores utilizados na configuração de exemplo. Os usuários podem substituí-los por outras combinações de teclas compatíveis.

O atalho de saída configurado encerra o aplicativo quando o console do PowerShell está em foco. Ele não interfere na função padrão de copiar do Ctrl+C no Firefox.

### Prompts configuráveis

O campo `prompt` é particularmente importante.

Ele define a finalidade da análise e determina como o modelo de IA deve interpretar a imagem capturada.

Os usuários podem personalizar o prompt para adaptar o aplicativo a diferentes tarefas.

Por exemplo, o agente pode ser configurado para:

- Analisar perguntas de entrevistas técnicas.
- Responder a perguntas de entrevistas de emprego.
- Explicar o código-fonte exibido no navegador.
- Analisar erros do compilador e mensagens de diagnóstico.
- Resumir artigos.
- Traduzir ou explicar o conteúdo visível.
- Analisar documentação técnica.

Não é necessário modificar o código-fonte do aplicativo para adaptá-lo a esses diferentes casos de uso.

### Exemplo 1: Entrevista técnica sobre C embarcado (Embedded C)

```json
{
    "prompt": "Analise a captura de tela anexada.\n\nEla contém uma pergunta de uma entrevista técnica sobre C embarcado (Embedded C).\n\nLeia a pergunta e prepare uma resposta concisa em inglês. A leitura da resposta não deve levar mais de 2 minutos.\n\nNão traduza a pergunta. Forneça uma resposta direta, como faria durante uma entrevista de emprego.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

### Exemplo 2: Perguntas gerais de entrevistas de emprego com respostas em polonês

```json
{
    "prompt": "Analise a captura de tela anexada.\n\nEla contém uma pergunta de uma entrevista de emprego.\n\nLeia a pergunta e prepare uma resposta concisa em polonês. A leitura da resposta não deve levar mais de 2 minutos.\n\nNão traduza a pergunta. Forneça uma resposta direta, como faria durante uma entrevista de emprego.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

Os prompts estão escritos em português, mas podem instruir o modelo a responder em qualquer idioma especificado.

**Importante:** O arquivo `config.json` pode ser modificado livremente. As alterações feitas nesse arquivo de configuração não são consideradas modificações do código-fonte de acordo com os termos da FoxAgent Shareware License.

## 7. Uso

### 7.1. Preparação do Firefox

As páginas HTML de exemplo estão disponíveis em:

```text
sample_questions/
```

Um dos exemplos é:

```text
sample_questions/embedded_c_test_02.html
```

Antes de iniciar uma análise, certifique-se de que:

1. A janela do Firefox contenha exatamente uma aba: a página que será analisada.
2. A janela do Firefox esteja completamente visível na tela.
3. Nenhuma outra janela cubra qualquer parte da janela do Firefox.
4. A janela do Firefox esteja ativa e com o foco do teclado.
5. A janela do Firefox mantenha o foco durante todo o processo de análise.

**Importante:**

- Pressione o atalho de análise configurado enquanto a janela do Firefox que será analisada estiver com o foco do teclado, e não enquanto o console do PowerShell estiver em foco.
- Não alterne para outro aplicativo ou janela durante a análise.
- Não minimize nem cubra a janela do Firefox enquanto a captura de tela estiver sendo realizada.

Se houver várias janelas do Firefox abertas, ative a janela específica que contém a página que você deseja analisar antes de pressionar o atalho de análise.

### 7.2. Iniciar o aplicativo

No diretório raiz do projeto, execute o seguinte comando:

```powershell
py .\src\main.py
```

O aplicativo exibe as informações de licença e as mensagens de inicialização no console do PowerShell.

### 7.3. Iniciar uma análise

Pressione o atalho de teclado configurado no campo `hotkey` de `config.json`.

A configuração de exemplo utiliza:

```text
Ctrl + Alt + F12
```

O aplicativo realizará as seguintes operações:

1. Identificará a janela ativa do Firefox.
2. Determinará a área visível do navegador.
3. Capturará a área visível do navegador.
4. Salvará a captura de tela no local especificado por `viewport_path`.
5. Enviará a captura de tela ao cliente de visão configurado.
6. Exibirá a resposta obtida no console.

### 7.4. Múltiplas análises

Você pode pressionar o atalho de análise configurado várias vezes durante uma única sessão do aplicativo para analisar novamente a área atualmente visível do Firefox.

Cada solicitação captura a área visível atual do navegador e a envia ao modelo de IA configurado.

As análises são executadas sequencialmente.

O aplicativo não executa várias solicitações de análise simultaneamente.

Se uma análise anterior ainda estiver em andamento, uma nova tentativa de ativar o atalho de análise será ignorada e a seguinte mensagem será exibida:

```text
Analysis already running. Hotkey ignored.
```

Assim que a análise anterior for concluída, o atalho poderá ser utilizado novamente.

### 7.5. Atalhos de teclado

Os atalhos de teclado podem ser configurados por meio de `config.json`.

| Campo de configuração | Valor de exemplo | Ação |
|---|---|---|
| `hotkey` | `Ctrl+Alt+F12` | Iniciar uma nova análise da área visível do navegador. |
| `exit_hotkey` | `Ctrl+C` | Encerrar o aplicativo. |

Os valores apresentados acima são exemplos da configuração fornecida. Não são atalhos fixos do aplicativo.

**Importante:** O atalho de saída configurado encerra o aplicativo quando o console do PowerShell está em foco. Ctrl+C mantém sua função padrão de copiar no Firefox.

## 8. Perguntas de exemplo

O diretório `sample_questions/` contém páginas HTML de exemplo destinadas a demonstrar e testar as funcionalidades do aplicativo.

Essas páginas podem ser abertas no Firefox e analisadas utilizando o prompt de IA configurado.

Exemplo:

```text
sample_questions/
    embedded_c_test_02.html
```

Os exemplos não se limitam ao C embarcado. Qualquer conteúdo que possa ser exibido claramente na área visível do Firefox pode potencialmente ser analisado.

## 9. Tratamento de erros e solução de problemas

O aplicativo inclui mecanismos de tratamento de erros para problemas operacionais comuns.

A tabela a seguir descreve alguns problemas típicos.

| Problema | Possível causa | Solução sugerida |
|---|---|---|
| `OPENAI_API_KEY is not set` | A variável de ambiente da chave de API não foi definida. | Configure `OPENAI_API_KEY` no PowerShell. |
| `401 Incorrect API key` | Chave de API inválida, expirada ou incorreta. | Gere uma nova chave de API e atualize a variável de ambiente. |
| Nenhuma resposta à solicitação de análise | Problema de configuração ou falha de comunicação com a API. | Verifique as variáveis de ambiente, a configuração da API e a conexão de rede. |
| Janela do Firefox não encontrada | O Firefox não está em execução ou sua janela não pode ser detectada. | Inicie o Firefox e tente novamente. |
| Não foi possível determinar a área visível do navegador | Não foi possível determinar a geometria da janela do Firefox. | Verifique o estado e a visibilidade da janela do Firefox. |
| Configuração inválida | Valores incorretos ou ausentes em `config.json`. | Verifique a sintaxe JSON e os campos de configuração. |
| `Analysis already running. Hotkey ignored.` | Uma solicitação de análise anterior ainda não foi concluída. | Aguarde a conclusão da análise atual. |

Nunca inclua chaves de API reais em logs de diagnóstico, capturas de tela ou relatórios compartilhados publicamente.

## 10. Arquitetura

O aplicativo segue uma arquitetura modular na qual os componentes individuais possuem responsabilidades claramente separadas.

### Fluxo de processamento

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
Saída do console
```

### Responsabilidades dos componentes

| Componente | Responsabilidade |
|---|---|
| `HotkeyListener` | Detecta os atalhos de teclado configurados. |
| `FirefoxDetector` | Identifica as janelas do Firefox. |
| `FirefoxViewport` | Determina a geometria da área visível do Firefox. |
| `ScreenCapture` | Captura a região especificada da tela. |
| `VisionClient` | Define a interface abstrata para análise de imagens. |
| `ManualVisionClient` | Fornece uma implementação de análise manual. |
| `MockVisionClient` | Simula respostas para fins de teste. |
| `OpenAIVisionClient` | Comunica-se com a API da OpenAI. |

### Extensibilidade

`VisionClient` é uma interface abstrata.

Essa estrutura permite a inclusão de clientes de visão adicionais ou implementações de análise personalizadas sem a necessidade de reprojetar os demais componentes do aplicativo.

## 11. Execução dos testes

O projeto inclui testes unitários para os componentes individuais do aplicativo e testes de integração para o cliente da OpenAI.

Os testes são executados utilizando a instalação global do Python.

Para executar todo o conjunto de testes a partir do diretório raiz do projeto:

```powershell
py -m unittest discover -s tests -v
```

A opção `-v` ativa a saída detalhada, exibindo os resultados individuais dos testes.

O ambiente global do Python deve ter todas as dependências necessárias instaladas.

## 12. Limitações

O aplicativo apresenta algumas limitações operacionais importantes.

### Análise baseada em capturas de tela

O agente captura o conteúdo visível na tela em vez de obter o conteúdo da página diretamente do Firefox.

Ele não realiza as seguintes operações:

- Leitura do código-fonte HTML de uma página.
- Acesso ao DOM do navegador.
- Obtenção de elementos ocultos da página.
- Rolagem automática de uma página.
- Análise de conteúdo fora da área visível capturada.

### Requisitos de visibilidade da janela

Toda a janela do Firefox que contém a página analisada deve estar visível.

Nenhuma outra janela pode cobri-la, nem mesmo parcialmente.

O aplicativo analisa a região capturada da tela, e não um documento isolado do navegador.

### Legibilidade da imagem

A qualidade da análise depende de vários fatores:

- Resolução da tela.
- Tamanho do texto.
- Qualidade da imagem.
- Visibilidade do conteúdo.
- Contraste e legibilidade.

O conteúdo muito pequeno, encoberto ou localizado fora da área visível do navegador pode não ser interpretado corretamente.

### Limitações das respostas da IA

As respostas geradas pela inteligência artificial podem conter erros ou imprecisões.

Os usuários devem verificar de forma independente as informações técnicas importantes e não devem considerar o conteúdo gerado pela IA como uma fonte de informações cuja exatidão seja garantida.

## 13. Privacidade e segurança

### Armazenamento das capturas de tela

O aplicativo salva localmente as capturas de tela realizadas.

O local padrão é especificado em `config.json`:

```json
"viewport_path": "captures/viewport.png"
```

A configuração `viewport_path` pode ser alterada para especificar outro local de armazenamento das capturas de tela.

A captura de tela pode conter qualquer informação visível na área de exibição do Firefox.

Antes de iniciar uma análise, os usuários devem verificar se a tela não contém informações sensíveis ou confidenciais.

### Transmissão de dados para a API da OpenAI

Ao utilizar o cliente de visão `openai`, a captura de tela obtida é transmitida à API da OpenAI para análise.

Isso significa que as informações visíveis na captura de tela podem ser compartilhadas com um serviço externo.

Os usuários devem consultar as políticas aplicáveis de uso de dados e privacidade da API da OpenAI antes de utilizar o aplicativo com informações confidenciais.

### Segurança da chave de API

A chave de API da OpenAI deve ser armazenada em uma variável de ambiente.

Nunca inclua chaves de API em commits do repositório ou em arquivos de configuração.

### Boas práticas de manutenção do repositório

Antes de publicar o repositório, certifique-se de que ele não contenha:

- Chaves de API reais.
- Capturas de tela privadas.
- Dados de configuração sensíveis.
- Informações pessoais ou confidenciais.

O diretório `captures/` destina-se ao armazenamento local de capturas de tela e não deve conter imagens privadas em commits enviados a repositórios públicos.

## 14. Licença

Firefox AI Agent é distribuído sob a **FoxAgent Shareware License, versão 1.0**.

O Programa NÃO é um software gratuito (freeware).

O direito de instalar e utilizar o Programa exige o pagamento de uma taxa única de licença de pelo menos USD 1,00 por usuário e por estação de trabalho.

Cada conta de usuário individual para a qual o Programa for instalado exige o pagamento de uma taxa de licença separada.

Cada computador físico e cada máquina virtual são considerados estações de trabalho distintas.

A redistribuição da versão original e não modificada do Programa é permitida sem necessidade de pagamento ou autorização prévia do Autor.

A modificação do código-fonte exige o consentimento prévio, expresso e por escrito do Autor, bem como o pagamento de uma taxa de licença acordada separadamente.

A modificação de `config.json` é expressamente permitida sem necessidade de consentimento ou pagamento adicional.

Os termos completos da licença estão disponíveis em:

```text
LICENSE.md
```

### Autor

**Grzegorz Dymek – GJP.data**

E-mail: g_dymek@o2.pl

PayPal: https://paypal.me/foxagentai

---

**Firefox AI Agent – Analisador da área visível do navegador baseado em inteligência artificial**

**FoxAgent Shareware License – Versão 1.0**