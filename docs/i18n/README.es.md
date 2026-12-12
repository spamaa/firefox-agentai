# Firefox AI Agent
### Analizador del área visible del navegador basado en inteligencia artificial

<p align="center">
  🌐 <strong>Idiomas</strong>
</p>

<p align="center">
  <a href="../../README.md">English</a> |
  <a href="README.ar.md">العربية</a> |
  <a href="README.cs.md">Čeština</a> |
  <a href="README.de.md">Deutsch</a> |
  <strong>Español</strong> |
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

Un agente de inteligencia artificial ligero, desarrollado en Python, que captura el área visible del navegador Firefox y utiliza las capacidades de visión artificial de OpenAI para analizar el contenido de la pantalla y proporcionar respuestas contextualizadas.

La aplicación permite a los usuarios analizar el contenido visible del navegador mediante una combinación de teclas configurable. Su comportamiento se controla mediante un prompt personalizable, lo que permite utilizarla para diferentes propósitos sin modificar el código de la aplicación.

El proyecto está disponible con el nombre **foxagent**.

---

## 1. Introducción

Firefox AI Agent es una aplicación de escritorio que combina la funcionalidad de captura de pantalla con el análisis de imágenes mediante inteligencia artificial.

La aplicación no interactúa directamente con la estructura interna de las páginas del navegador. En su lugar, captura la ventana visible de Firefox y envía la captura de pantalla resultante a un cliente de visión configurable.

El modelo de IA analiza la captura de pantalla de acuerdo con las instrucciones definidas en `config.json`.

La aplicación es una herramienta de análisis basada en inteligencia artificial, no un sistema autónomo de automatización del navegador.

No navega de forma autónoma por sitios web, no hace clic en elementos, no completa formularios ni ejecuta acciones en el navegador.

## 2. Características

- Captura del área visible del navegador Firefox.
- Análisis de capturas de pantalla mediante las capacidades de visión artificial de OpenAI.
- Prompts de IA configurables sin modificar el código de la aplicación.
- Ruta de almacenamiento de capturas de pantalla configurable.
- Combinaciones de teclas configurables.
- Tres implementaciones del cliente de visión: OpenAI, Mock y Manual.
- Múltiples análisis secuenciales durante una misma sesión de la aplicación.
- Protección contra solicitudes de análisis simultáneas.
- Almacenamiento local de capturas de pantalla.
- Arquitectura modular basada en una interfaz abstracta VisionClient.
- Pruebas unitarias y de integración.

### Clientes de visión compatibles

| Cliente | Descripción |
|---|---|
| `openai` | Realiza un análisis real de imágenes utilizando la API de OpenAI. |
| `mock` | Simula respuestas de IA para realizar pruebas de la aplicación. |
| `manual` | Proporciona un punto de extensión para implementar un análisis personalizado definido por el usuario. |

## 3. Requisitos

### Plataformas compatibles

- Sistema operativo: Windows 10 / Windows 11.
- Navegador: Mozilla Firefox.
- Python: versión 3.12 o posterior.
- PowerShell: necesario para la instalación y ejecución de la aplicación.

Actualmente, la aplicación solo es compatible con Windows y Mozilla Firefox.

### Instalación de Python

1. Descargue el instalador de Python desde el sitio web oficial:

   https://www.python.org/downloads/windows/

2. Ejecute el instalador.
3. Active la opción para agregar Python a la variable de entorno PATH.
4. Asegúrese de que Python Launcher esté instalado.
5. Verifique la instalación en PowerShell:

```powershell
py --version
```

El comando debería mostrar Python 3.12 o una versión posterior.

## 4. Instalación

### 4.1. Clonar el repositorio

```powershell
git clone https://github.com/spamaa/firefox-agentai.git
cd firefox-agentai
```

### 4.2. Instalar las dependencias

La aplicación utiliza la instalación global de Python. No requiere un entorno virtual.

Las dependencias del proyecto se enumeran en `requirements.txt`.

Instálelas mediante el siguiente comando:

```powershell
py -m pip install -r requirements.txt
```

Los paquetes de Python necesarios son:

- `pywin32`
- `mss`
- `Pillow`
- `psutil`
- `pywinauto`
- `openai`

Si falta alguna biblioteca necesaria, instálela utilizando el gestor global de paquetes de Python:

```powershell
py -m pip install package_name
```

**Importante:** Los comandos anteriores instalan los paquetes en el entorno global de Python, no en un entorno virtual.

## 5. Configuración de OpenAI

Para utilizar el cliente de visión de OpenAI, necesita una clave de API de OpenAI.

### 5.1. Obtener una clave de API

1. Abra la plataforma de la API de OpenAI:

   https://platform.openai.com/

2. Inicie sesión en su cuenta.
3. Acceda a la sección «API Keys».
4. Cree una nueva clave de API.
5. Copie la clave y guárdela en un lugar seguro.

### 5.2. Configurar la clave de API

La aplicación lee la clave de API de la variable de entorno `OPENAI_API_KEY`.

Para la sesión actual de PowerShell:

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

Para configurar la variable de forma permanente en su cuenta de usuario de Windows:

```powershell
setx OPENAI_API_KEY "your-api-key"
```

Después de utilizar `setx`, abra una nueva ventana de PowerShell.

**Advertencia de seguridad:**

- Nunca introduzca su clave de API real en `config.json`.
- Nunca incluya claves de API en commits enviados a GitHub.
- Nunca comparta públicamente su clave de API.
- No incluya claves de API reales en capturas de pantalla ni en la documentación.

### 5.3. Facturación de la API y selección del modelo

Una suscripción a ChatGPT no incluye automáticamente el uso de la API de OpenAI.

El acceso a la API y su facturación se gestionan de forma independiente de las suscripciones a ChatGPT.

El uso de la API puede requerir una cuenta de facturación correctamente configurada y saldo disponible.

Los costes de la API dependen del modelo seleccionado y del número de solicitudes.

La variable de entorno `OPENAI_MODEL` determina qué modelo se utiliza para el análisis.

Por ejemplo:

```powershell
$env:OPENAI_MODEL = "your-supported-model"
```

Utilice un modelo con capacidades de visión artificial compatible con la aplicación.

## 6. Configuración de la aplicación

El comportamiento de la aplicación se controla mediante `config.json`.

El archivo de configuración permite a los usuarios modificar las instrucciones de análisis y los ajustes de la aplicación sin cambiar el código fuente.

### Campos de configuración

| Campo | Descripción |
|---|---|
| `prompt` | Instrucciones que definen lo que el modelo de IA debe hacer con la captura de pantalla obtenida. |
| `viewport_path` | Ruta en la que se guarda la captura de pantalla. Esta ubicación se puede personalizar. |
| `vision_client` | Selecciona el cliente de visión: `manual`, `mock` u `openai`. |
| `hotkey` | Combinación de teclas configurable utilizada para iniciar un análisis. |
| `exit_hotkey` | Combinación de teclas configurable utilizada para finalizar la aplicación desde la consola. |

### Ubicación configurable de las capturas de pantalla

El parámetro `viewport_path` especifica dónde se guarda la captura del área visible de Firefox.

Por ejemplo:

```json
"viewport_path": "captures/viewport.png"
```

La ruta se puede cambiar para guardar el archivo en otra ubicación editando `config.json`.

Esto permite a los usuarios elegir dónde se almacenan las capturas de pantalla sin modificar el código fuente de la aplicación.

### Combinaciones de teclas configurables

Las combinaciones de teclas de la aplicación no están codificadas de forma fija en el código fuente. Ambas combinaciones pueden modificarse en `config.json`.

- `hotkey` especifica la combinación de teclas utilizada para iniciar el análisis del área visible del navegador.
- `exit_hotkey` especifica la combinación de teclas utilizada para finalizar la aplicación.

Por ejemplo:

```json
"hotkey": "ctrl+alt+f12",
"exit_hotkey": "ctrl+c"
```

Estos son los valores utilizados en la configuración de ejemplo. Los usuarios pueden sustituirlos por otras combinaciones de teclas compatibles.

La combinación de teclas configurada para salir finaliza la aplicación cuando la consola de PowerShell tiene el foco. No anula la función estándar de copiar de Ctrl+C en Firefox.

### Prompts configurables

El campo `prompt` es especialmente importante.

Define el propósito del análisis y determina cómo debe interpretar el modelo de IA la imagen capturada.

Los usuarios pueden personalizar el prompt para adaptar la aplicación a diferentes tareas.

Por ejemplo, el agente puede configurarse para:

- Analizar preguntas de entrevistas técnicas.
- Responder a preguntas de entrevistas de trabajo.
- Explicar el código fuente mostrado en el navegador.
- Analizar errores del compilador y mensajes de diagnóstico.
- Resumir artículos.
- Traducir o explicar contenido visible.
- Analizar documentación técnica.

No es necesario modificar el código fuente de la aplicación para adaptarla a estos casos de uso.

### Ejemplo 1: Entrevista técnica sobre Embedded C

```json
{
    "prompt": "Analiza la captura de pantalla adjunta.\n\nContiene una pregunta de una entrevista técnica sobre Embedded C.\n\nLee la pregunta y prepara una respuesta concisa en inglés. La lectura de la respuesta no debe durar más de 2 minutos.\n\nNo traduzcas la pregunta. Proporciona una respuesta directa, como lo harías en una entrevista de trabajo.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

### Ejemplo 2: Preguntas generales de entrevistas de trabajo con respuestas en polaco

```json
{
    "prompt": "Analiza la captura de pantalla adjunta.\n\nContiene una pregunta de una entrevista de trabajo.\n\nLee la pregunta y prepara una respuesta concisa en polaco. La lectura de la respuesta no debe durar más de 2 minutos.\n\nNo traduzcas la pregunta. Proporciona una respuesta directa, como lo harías en una entrevista de trabajo.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

Los prompts están escritos en español, pero pueden indicar al modelo que responda en cualquier idioma especificado.

**Importante:** El archivo `config.json` puede modificarse libremente. Las modificaciones de este archivo de configuración no se consideran modificaciones del código fuente según los términos de la FoxAgent Shareware License.

## 7. Uso

### 7.1. Preparación de Firefox

Las páginas HTML de ejemplo están disponibles en:

```text
sample_questions/
```

Uno de los ejemplos es:

```text
sample_questions/embedded_c_test_02.html
```

Antes de iniciar un análisis, asegúrese de que:

1. La ventana de Firefox contenga exactamente una pestaña: la página que se va a analizar.
2. La ventana de Firefox sea completamente visible en la pantalla.
3. Ninguna otra ventana cubra parte alguna de la ventana de Firefox.
4. La ventana de Firefox esté activa y tenga el foco del teclado.
5. La ventana de Firefox mantenga el foco durante todo el proceso de análisis.

**Importante:**

- Pulse la combinación de teclas configurada para iniciar el análisis mientras la ventana de Firefox que se va a analizar tenga el foco del teclado, no mientras la consola de PowerShell tenga el foco.
- No cambie a otra aplicación o ventana durante el análisis.
- No minimice ni cubra la ventana de Firefox mientras se realiza la captura de pantalla.

Si hay varias ventanas de Firefox abiertas, active la ventana específica que contiene la página que desea analizar antes de pulsar la combinación de teclas de análisis.

### 7.2. Iniciar la aplicación

Desde el directorio raíz del proyecto, ejecute:

```powershell
py .\src\main.py
```

La aplicación muestra la información de su licencia y los mensajes de inicio en la consola de PowerShell.

### 7.3. Iniciar un análisis

Pulse la combinación de teclas configurada en el campo `hotkey` de `config.json`.

La configuración de ejemplo utiliza:

```text
Ctrl + Alt + F12
```

La aplicación realizará las siguientes acciones:

1. Identificará la ventana activa de Firefox.
2. Determinará el área visible del navegador.
3. Capturará el área visible del navegador.
4. Guardará la captura de pantalla en la ubicación especificada mediante `viewport_path`.
5. Enviará la captura de pantalla al cliente de visión configurado.
6. Mostrará la respuesta obtenida en la consola.

### 7.4. Múltiples análisis

Puede pulsar varias veces la combinación de teclas configurada para el análisis durante una misma sesión de la aplicación con el fin de volver a analizar el área visible actual de Firefox.

Cada solicitud captura el área visible actual del navegador y la envía al modelo de IA configurado.

Los análisis se ejecutan de forma secuencial.

La aplicación no ejecuta varias solicitudes de análisis simultáneamente.

Si un análisis anterior todavía está en curso, se ignorará una nueva pulsación de la combinación de teclas de análisis y se mostrará el siguiente mensaje:

```text
Analysis already running. Hotkey ignored.
```

Una vez finalizado el análisis anterior, se podrá volver a utilizar la combinación de teclas.

### 7.5. Combinaciones de teclas

Las combinaciones de teclas pueden configurarse mediante `config.json`.

| Campo de configuración | Valor de ejemplo | Acción |
|---|---|---|
| `hotkey` | `Ctrl+Alt+F12` | Iniciar un nuevo análisis del área visible del navegador. |
| `exit_hotkey` | `Ctrl+C` | Finalizar la aplicación. |

Los valores mostrados anteriormente son ejemplos de la configuración proporcionada. No son combinaciones de teclas fijas de la aplicación.

**Importante:** La combinación de teclas configurada para salir finaliza la aplicación cuando la consola de PowerShell tiene el foco. Ctrl+C conserva su función estándar de copiar en Firefox.

## 8. Preguntas de ejemplo

El directorio `sample_questions/` contiene páginas HTML de ejemplo destinadas a demostrar y probar las capacidades de la aplicación.

Estas páginas pueden abrirse en Firefox y analizarse mediante el prompt de IA configurado.

Ejemplo:

```text
sample_questions/
    embedded_c_test_02.html
```

Los ejemplos no se limitan a Embedded C. En principio, puede analizarse cualquier contenido que se muestre claramente en el área visible de Firefox.

## 9. Gestión de errores y solución de problemas

La aplicación incluye mecanismos de gestión de errores para los problemas de funcionamiento más comunes.

La siguiente tabla describe algunos problemas habituales.

| Problema | Posible causa | Solución recomendada |
|---|---|---|
| `OPENAI_API_KEY is not set` | Falta la variable de entorno de la clave de API. | Configure `OPENAI_API_KEY` en PowerShell. |
| `401 Incorrect API key` | Clave de API no válida, caducada o incorrecta. | Genere una nueva clave de API y actualice la variable de entorno. |
| No se obtiene respuesta al análisis | Problema de configuración o error de comunicación con la API. | Compruebe las variables de entorno, la configuración de la API y la conexión de red. |
| No se encuentra la ventana de Firefox | Firefox no se está ejecutando o no se puede detectar su ventana. | Inicie Firefox y vuelva a intentarlo. |
| No se puede determinar el área visible del navegador | No se ha podido determinar la geometría de la ventana de Firefox. | Compruebe el estado y la visibilidad de la ventana de Firefox. |
| Configuración no válida | Valores incorrectos o ausentes en `config.json`. | Compruebe la sintaxis JSON y los campos de configuración. |
| `Analysis already running. Hotkey ignored.` | Una solicitud de análisis anterior aún no ha finalizado. | Espere hasta que finalice el análisis actual. |

Nunca incluya claves de API reales en registros de diagnóstico, capturas de pantalla ni informes compartidos públicamente.

## 10. Arquitectura

La aplicación sigue una arquitectura modular en la que cada componente tiene responsabilidades claramente diferenciadas.

### Flujo de procesamiento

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
Salida de consola
```

### Responsabilidades de los componentes

| Componente | Responsabilidad |
|---|---|
| `HotkeyListener` | Detecta las combinaciones de teclas configuradas. |
| `FirefoxDetector` | Identifica las ventanas de Firefox. |
| `FirefoxViewport` | Determina la geometría del área visible de Firefox. |
| `ScreenCapture` | Captura la región especificada de la pantalla. |
| `VisionClient` | Define la interfaz abstracta para el análisis de imágenes. |
| `ManualVisionClient` | Proporciona una implementación de análisis manual. |
| `MockVisionClient` | Simula respuestas para realizar pruebas. |
| `OpenAIVisionClient` | Se comunica con la API de OpenAI. |

### Extensibilidad

`VisionClient` es una interfaz abstracta.

Este diseño permite incorporar clientes de visión adicionales o implementaciones de análisis personalizadas sin necesidad de rediseñar los demás componentes de la aplicación.

## 11. Ejecución de pruebas

El proyecto incluye pruebas unitarias para los componentes individuales de la aplicación y pruebas de integración para el cliente de OpenAI.

Las pruebas se ejecutan utilizando la instalación global de Python.

Para ejecutar el conjunto completo de pruebas desde el directorio raíz del proyecto:

```powershell
py -m unittest discover -s tests -v
```

La opción `-v` activa la salida detallada y muestra los resultados individuales de las pruebas.

El entorno global de Python debe tener instaladas las dependencias necesarias.

## 12. Limitaciones

La aplicación presenta varias limitaciones importantes de funcionamiento.

### Análisis basado en capturas de pantalla

El agente captura el contenido visible de la pantalla en lugar de obtener el contenido de la página directamente desde Firefox.

El agente no realiza las siguientes acciones:

- Leer el código fuente HTML de una página.
- Acceder al DOM del navegador.
- Obtener elementos ocultos de una página.
- Desplazarse automáticamente por una página.
- Analizar contenido situado fuera del área visible capturada.

### Requisitos de visibilidad de la ventana

La ventana de Firefox que contiene la página analizada debe estar completamente visible.

Ninguna otra ventana puede cubrirla, ni siquiera parcialmente.

La aplicación analiza la región capturada de la pantalla, no un documento aislado del navegador.

### Legibilidad de la imagen

La calidad del análisis depende de varios factores:

- Resolución de la pantalla.
- Tamaño del texto.
- Calidad de la imagen.
- Visibilidad del contenido.
- Contraste y legibilidad.

Es posible que el contenido demasiado pequeño, oculto o situado fuera del área visible del navegador no se interprete correctamente.

### Limitaciones de las respuestas de la IA

Las respuestas generadas por inteligencia artificial pueden contener errores o imprecisiones.

Los usuarios deben verificar de forma independiente la información técnica importante y no deben considerar el contenido generado por IA como una fuente de información cuya veracidad esté garantizada.

## 13. Privacidad y seguridad

### Almacenamiento de capturas de pantalla

La aplicación guarda localmente las capturas de pantalla obtenidas.

La ubicación predeterminada se especifica en `config.json`:

```json
"viewport_path": "captures/viewport.png"
```

El parámetro `viewport_path` puede modificarse para especificar una ubicación diferente para las capturas de pantalla.

La captura de pantalla puede contener cualquier información visible en el área de visualización de Firefox.

Los usuarios deben comprobar que la pantalla no contenga información sensible o confidencial antes de iniciar un análisis.

### Transmisión de datos a la API de OpenAI

Cuando se utiliza el cliente de visión `openai`, la captura de pantalla obtenida se transmite a la API de OpenAI para su análisis.

Esto significa que la información visible en la captura de pantalla puede compartirse con un servicio externo.

Los usuarios deben consultar las políticas aplicables de uso de datos y privacidad de la API de OpenAI antes de utilizar la aplicación con información confidencial.

### Seguridad de la clave de API

La clave de API de OpenAI debe almacenarse en una variable de entorno.

Nunca incluya claves de API en commits del repositorio ni en archivos de configuración.

### Buenas prácticas de mantenimiento del repositorio

Antes de publicar el repositorio, asegúrese de que no contenga:

- Claves de API reales.
- Capturas de pantalla privadas.
- Datos de configuración sensibles.
- Información personal o confidencial.

El directorio `captures/` está destinado al almacenamiento local de capturas de pantalla y no debe contener imágenes privadas en los commits de repositorios públicos.

## 14. Licencia

Firefox AI Agent se distribuye bajo la **FoxAgent Shareware License, versión 1.0**.

El Programa NO es software gratuito (freeware).

El derecho a instalar y utilizar el Programa requiere el pago de una tarifa única de licencia de al menos 1,00 USD por usuario y por estación de trabajo.

Cada cuenta de usuario individual para la que se instale el Programa requiere el pago de una tarifa de licencia independiente.

Cada equipo físico y cada máquina virtual se consideran una estación de trabajo independiente.

Se permite la redistribución de la versión original y sin modificar del Programa sin necesidad de realizar ningún pago ni obtener autorización previa del Autor.

La modificación del código fuente requiere el consentimiento previo, expreso y por escrito del Autor, así como el pago de una tarifa de licencia acordada por separado.

La modificación de `config.json` está expresamente permitida sin necesidad de consentimiento ni pago adicionales.

Los términos completos de la licencia están disponibles en:

```text
LICENSE.md
```

### Autor

**Grzegorz Dymek – GJP.data**

Correo electrónico: g_dymek@o2.pl

PayPal: https://paypal.me/foxagentai

---

**Firefox AI Agent – Analizador del área visible del navegador basado en inteligencia artificial**

**FoxAgent Shareware License – Versión 1.0**