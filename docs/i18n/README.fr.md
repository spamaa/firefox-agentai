# Firefox AI Agent
### Analyseur de la zone visible du navigateur basé sur l’intelligence artificielle

<p align="center">
  🌐 <strong>Langues</strong>
</p>

<p align="center">
  <a href="../../README.md">English</a> |
  <a href="README.ar.md">العربية</a> |
  <a href="README.cs.md">Čeština</a> |
  <a href="README.de.md">Deutsch</a> |
  <a href="README.es.md">Español</a> |
  <strong>Français</strong> |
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

Un agent d’intelligence artificielle léger, développé en Python, qui capture la zone visible du navigateur Firefox et utilise les capacités de vision d’OpenAI pour analyser le contenu affiché à l’écran et fournir des réponses contextualisées.

L’application permet aux utilisateurs d’analyser le contenu visible du navigateur en appuyant sur un raccourci clavier configurable. Son comportement est contrôlé par un prompt personnalisable, ce qui permet de l’utiliser à différentes fins sans modifier le code de l’application.

Le projet est disponible sous le nom **foxagent**.

---

## 1. Introduction

Firefox AI Agent est une application de bureau qui associe des fonctionnalités de capture d’écran à une analyse d’images basée sur l’intelligence artificielle.

L’application n’interagit pas directement avec la structure interne des pages du navigateur. Elle capture la fenêtre visible de Firefox et envoie la capture d’écran obtenue à un client de vision configurable.

Le modèle d’IA analyse la capture d’écran conformément aux instructions définies dans `config.json`.

L’application est un outil d’analyse basé sur l’intelligence artificielle et non un système autonome d’automatisation du navigateur.

Elle ne navigue pas de manière autonome sur les sites web, ne clique pas sur des éléments, ne remplit pas de formulaires et n’exécute aucune action dans le navigateur.

## 2. Fonctionnalités

- Capture de la zone visible du navigateur Firefox.
- Analyse des captures d’écran à l’aide des capacités de vision d’OpenAI.
- Prompts d’IA configurables sans modification du code de l’application.
- Chemin de stockage des captures d’écran configurable.
- Raccourcis clavier configurables.
- Trois implémentations du client de vision : OpenAI, Mock et Manual.
- Plusieurs analyses successives au cours d’une même session de l’application.
- Protection contre les demandes d’analyse simultanées.
- Stockage local des captures d’écran.
- Architecture modulaire reposant sur une interface abstraite VisionClient.
- Tests unitaires et tests d’intégration.

### Clients de vision pris en charge

| Client | Description |
|---|---|
| `openai` | Effectue une véritable analyse d’images à l’aide de l’API d’OpenAI. |
| `mock` | Simule les réponses de l’IA afin de tester l’application. |
| `manual` | Fournit un point d’extension permettant de créer une implémentation personnalisée de l’analyse définie par l’utilisateur. |

## 3. Prérequis

### Plateformes prises en charge

- Système d’exploitation : Windows 10 / Windows 11.
- Navigateur : Mozilla Firefox.
- Python : version 3.12 ou ultérieure.
- PowerShell : requis pour l’installation et l’exécution de l’application.

Actuellement, l’application prend uniquement en charge Windows et Mozilla Firefox.

### Installation de Python

1. Téléchargez le programme d’installation de Python depuis le site officiel :

   https://www.python.org/downloads/windows/

2. Exécutez le programme d’installation.
3. Activez l’option permettant d’ajouter Python à la variable d’environnement PATH.
4. Assurez-vous que Python Launcher est installé.
5. Vérifiez l’installation dans PowerShell :

```powershell
py --version
```

La commande doit afficher Python 3.12 ou une version ultérieure.

## 4. Installation

### 4.1. Cloner le dépôt

```powershell
git clone https://github.com/spamaa/firefox-agentai.git
cd firefox-agentai
```

### 4.2. Installer les dépendances

L’application utilise l’installation globale de Python. Elle ne nécessite pas d’environnement virtuel.

Les dépendances du projet sont répertoriées dans `requirements.txt`.

Installez-les à l’aide de la commande suivante :

```powershell
py -m pip install -r requirements.txt
```

Les paquets Python requis sont les suivants :

- `pywin32`
- `mss`
- `Pillow`
- `psutil`
- `pywinauto`
- `openai`

Si une bibliothèque requise est manquante, installez-la à l’aide du gestionnaire global de paquets Python :

```powershell
py -m pip install package_name
```

**Important :** Les commandes ci-dessus installent les paquets dans l’environnement Python global et non dans un environnement virtuel.

## 5. Configuration d’OpenAI

Pour utiliser le client de vision d’OpenAI, vous avez besoin d’une clé API OpenAI.

### 5.1. Obtenir une clé API

1. Ouvrez la plateforme de l’API d’OpenAI :

   https://platform.openai.com/

2. Connectez-vous à votre compte.
3. Accédez à la section « API Keys ».
4. Créez une nouvelle clé API.
5. Copiez la clé et conservez-la en lieu sûr.

### 5.2. Configurer la clé API

L’application lit la clé API à partir de la variable d’environnement `OPENAI_API_KEY`.

Pour la session PowerShell en cours :

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

Pour configurer cette variable de manière permanente pour votre compte utilisateur Windows :

```powershell
setx OPENAI_API_KEY "your-api-key"
```

Après avoir utilisé `setx`, ouvrez une nouvelle fenêtre PowerShell.

**Avertissement de sécurité :**

- N’inscrivez jamais votre véritable clé API dans `config.json`.
- N’incluez jamais de clés API dans les commits envoyés sur GitHub.
- Ne partagez jamais publiquement votre clé API.
- N’incluez pas de véritables clés API dans les captures d’écran ou la documentation.

### 5.3. Facturation de l’API et sélection du modèle

Un abonnement à ChatGPT n’inclut pas automatiquement l’utilisation de l’API d’OpenAI.

L’accès à l’API et sa facturation sont gérés indépendamment des abonnements à ChatGPT.

L’utilisation de l’API peut nécessiter un compte de facturation correctement configuré et un solde disponible suffisant.

Les coûts liés à l’API dépendent du modèle sélectionné et du nombre de requêtes.

La variable d’environnement `OPENAI_MODEL` détermine le modèle utilisé pour l’analyse.

Par exemple :

```powershell
$env:OPENAI_MODEL = "your-supported-model"
```

Utilisez un modèle doté de capacités de vision et pris en charge par l’application.

## 6. Configuration de l’application

Le comportement de l’application est contrôlé par le fichier `config.json`.

Le fichier de configuration permet aux utilisateurs de modifier les instructions d’analyse et les paramètres de l’application sans modifier le code source.

### Champs de configuration

| Champ | Description |
|---|---|
| `prompt` | Instructions définissant ce que le modèle d’IA doit faire avec la capture d’écran obtenue. |
| `viewport_path` | Chemin d’enregistrement de la capture d’écran. Cet emplacement peut être personnalisé. |
| `vision_client` | Sélectionne le client de vision : `manual`, `mock` ou `openai`. |
| `hotkey` | Raccourci clavier configurable permettant de lancer une analyse. |
| `exit_hotkey` | Raccourci clavier configurable permettant de quitter l’application depuis la console. |

### Emplacement configurable des captures d’écran

Le paramètre `viewport_path` indique l’emplacement d’enregistrement de la capture de la zone visible de Firefox.

Par exemple :

```json
"viewport_path": "captures/viewport.png"
```

Le chemin peut être remplacé par un autre emplacement de fichier en modifiant `config.json`.

Cela permet aux utilisateurs de choisir l’emplacement de stockage des captures d’écran sans modifier le code source de l’application.

### Raccourcis clavier configurables

Les raccourcis clavier de l’application ne sont pas codés en dur dans le code source. Les deux raccourcis peuvent être modifiés dans `config.json`.

- `hotkey` définit le raccourci utilisé pour lancer l’analyse de la zone visible du navigateur.
- `exit_hotkey` définit le raccourci utilisé pour quitter l’application.

Par exemple :

```json
"hotkey": "ctrl+alt+f12",
"exit_hotkey": "ctrl+c"
```

Il s’agit des valeurs utilisées dans l’exemple de configuration. Les utilisateurs peuvent les remplacer par d’autres combinaisons de touches prises en charge.

Le raccourci configuré pour quitter l’application met fin à son exécution lorsque la console PowerShell a le focus. Il ne désactive pas la fonction standard de copie de Ctrl+C dans Firefox.

### Prompts configurables

Le champ `prompt` est particulièrement important.

Il définit l’objectif de l’analyse et détermine la manière dont le modèle d’IA doit interpréter l’image capturée.

Les utilisateurs peuvent personnaliser le prompt afin d’adapter l’application à différentes tâches.

Par exemple, l’agent peut être configuré pour :

- Analyser des questions d’entretien technique.
- Répondre à des questions d’entretien d’embauche.
- Expliquer du code source affiché dans le navigateur.
- Analyser des erreurs de compilation et des messages de diagnostic.
- Résumer des articles.
- Traduire ou expliquer le contenu visible.
- Analyser de la documentation technique.

Aucune modification du code source de l’application n’est nécessaire pour l’adapter à ces différents cas d’utilisation.

### Exemple 1 : Entretien technique sur le langage C embarqué

```json
{
    "prompt": "Analyse la capture d’écran jointe.\n\nElle contient une question d’entretien technique portant sur le langage C embarqué (Embedded C).\n\nLis la question et prépare une réponse concise en anglais. La lecture de la réponse ne doit pas prendre plus de 2 minutes.\n\nNe traduis pas la question. Fournis une réponse directe, comme tu le ferais lors d’un entretien d’embauche.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

### Exemple 2 : Questions générales d’entretien d’embauche avec réponses en polonais

```json
{
    "prompt": "Analyse la capture d’écran jointe.\n\nElle contient une question d’entretien d’embauche.\n\nLis la question et prépare une réponse concise en polonais. La lecture de la réponse ne doit pas prendre plus de 2 minutes.\n\nNe traduis pas la question. Fournis une réponse directe, comme tu le ferais lors d’un entretien d’embauche.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

Les prompts sont rédigés en français, mais ils peuvent demander au modèle de répondre dans n’importe quelle langue spécifiée.

**Important :** Le fichier `config.json` peut être modifié librement. Les modifications apportées à ce fichier de configuration ne sont pas considérées comme des modifications du code source au sens de la FoxAgent Shareware License.

## 7. Utilisation

### 7.1. Préparation de Firefox

Des pages HTML d’exemple sont disponibles dans le répertoire suivant :

```text
sample_questions/
```

Voici un exemple :

```text
sample_questions/embedded_c_test_02.html
```

Avant de lancer une analyse, assurez-vous que :

1. La fenêtre Firefox contient exactement un seul onglet : la page à analyser.
2. La fenêtre Firefox est entièrement visible à l’écran.
3. Aucune autre fenêtre ne recouvre une partie de la fenêtre Firefox.
4. La fenêtre Firefox est active et possède le focus clavier.
5. La fenêtre Firefox conserve le focus pendant toute la durée du processus d’analyse.

**Important :**

- Appuyez sur le raccourci clavier configuré pour lancer l’analyse lorsque la fenêtre Firefox à analyser possède le focus clavier, et non lorsque la console PowerShell possède le focus.
- Ne basculez pas vers une autre application ou une autre fenêtre pendant l’analyse.
- Ne réduisez pas et ne recouvrez pas la fenêtre Firefox pendant la réalisation de la capture d’écran.

Si plusieurs fenêtres Firefox sont ouvertes, activez celle qui contient la page que vous souhaitez analyser avant d’appuyer sur le raccourci clavier d’analyse.

### 7.2. Démarrage de l’application

Depuis le répertoire racine du projet, exécutez la commande suivante :

```powershell
py .\src\main.py
```

L’application affiche les informations relatives à sa licence ainsi que les messages de démarrage dans la console PowerShell.

### 7.3. Lancement d’une analyse

Appuyez sur le raccourci clavier configuré dans le champ `hotkey` du fichier `config.json`.

L’exemple de configuration utilise le raccourci suivant :

```text
Ctrl + Alt + F12
```

L’application effectue les opérations suivantes :

1. Identification de la fenêtre Firefox active.
2. Détermination de la zone visible du navigateur.
3. Capture de la zone visible du navigateur.
4. Enregistrement de la capture d’écran à l’emplacement spécifié par `viewport_path`.
5. Envoi de la capture d’écran au client de vision configuré.
6. Affichage de la réponse obtenue dans la console.

### 7.4. Analyses multiples

Vous pouvez appuyer plusieurs fois sur le raccourci clavier d’analyse configuré au cours d’une même session de l’application afin d’analyser à nouveau la zone actuellement visible de Firefox.

Chaque requête entraîne la capture de la zone visible actuelle du navigateur et son envoi au modèle d’IA configuré.

Les analyses sont exécutées de manière séquentielle.

L’application n’exécute pas plusieurs demandes d’analyse simultanément.

Si une analyse précédente est toujours en cours, toute nouvelle pression sur le raccourci clavier d’analyse est ignorée et le message suivant s’affiche :

```text
Analysis already running. Hotkey ignored.
```

Une fois l’analyse précédente terminée, le raccourci clavier peut être utilisé à nouveau.

### 7.5. Raccourcis clavier

Les raccourcis clavier sont configurables dans `config.json`.

| Champ de configuration | Valeur d’exemple | Action |
|---|---|---|
| `hotkey` | `Ctrl+Alt+F12` | Lancer une nouvelle analyse de la zone visible du navigateur. |
| `exit_hotkey` | `Ctrl+C` | Quitter l’application. |

Les valeurs indiquées ci-dessus sont des exemples issus de la configuration fournie. Il ne s’agit pas de raccourcis clavier fixes de l’application.

**Important :** Le raccourci configuré pour quitter l’application met fin à son exécution lorsque la console PowerShell possède le focus. Ctrl+C conserve sa fonction standard de copie dans Firefox.

## 8. Exemples de questions

Le répertoire `sample_questions/` contient des pages HTML d’exemple destinées à démontrer et à tester les fonctionnalités de l’application.

Ces pages peuvent être ouvertes dans Firefox et analysées à l’aide du prompt d’IA configuré.

Exemple :

```text
sample_questions/
    embedded_c_test_02.html
```

Les exemples ne se limitent pas au langage C embarqué. Tout contenu pouvant être affiché de manière suffisamment lisible dans la zone visible de Firefox peut potentiellement être analysé.

## 9. Gestion des erreurs et dépannage

L’application intègre des mécanismes de gestion des erreurs pour les problèmes de fonctionnement courants.

Le tableau suivant présente quelques problèmes fréquents.

| Problème | Cause possible | Solution recommandée |
|---|---|---|
| `OPENAI_API_KEY is not set` | La variable d’environnement de la clé API est absente. | Configurez `OPENAI_API_KEY` dans PowerShell. |
| `401 Incorrect API key` | Clé API non valide, expirée ou incorrecte. | Générez une nouvelle clé API et mettez à jour la variable d’environnement. |
| Aucune réponse à la demande d’analyse | Problème de configuration ou échec de communication avec l’API. | Vérifiez les variables d’environnement, la configuration de l’API et la connexion réseau. |
| Fenêtre Firefox introuvable | Firefox n’est pas en cours d’exécution ou sa fenêtre ne peut pas être détectée. | Démarrez Firefox et réessayez. |
| Impossible de déterminer la zone visible du navigateur | La géométrie de la fenêtre Firefox n’a pas pu être déterminée. | Vérifiez l’état et la visibilité de la fenêtre Firefox. |
| Configuration non valide | Valeurs incorrectes ou manquantes dans `config.json`. | Vérifiez la syntaxe JSON et les champs de configuration. |
| `Analysis already running. Hotkey ignored.` | Une demande d’analyse précédente n’est pas encore terminée. | Attendez la fin de l’analyse en cours. |

N’incluez jamais de véritables clés API dans les journaux de diagnostic, les captures d’écran ou les rapports partagés publiquement.

## 10. Architecture

L’application repose sur une architecture modulaire dans laquelle les responsabilités des différents composants sont clairement séparées.

### Flux de traitement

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
Sortie de la console
```

### Responsabilités des composants

| Composant | Responsabilité |
|---|---|
| `HotkeyListener` | Détecte les raccourcis clavier configurés. |
| `FirefoxDetector` | Identifie les fenêtres Firefox. |
| `FirefoxViewport` | Détermine la géométrie de la zone visible de Firefox. |
| `ScreenCapture` | Capture la région spécifiée de l’écran. |
| `VisionClient` | Définit l’interface abstraite pour l’analyse d’images. |
| `ManualVisionClient` | Fournit une implémentation de l’analyse manuelle. |
| `MockVisionClient` | Simule des réponses à des fins de test. |
| `OpenAIVisionClient` | Communique avec l’API d’OpenAI. |

### Extensibilité

`VisionClient` est une interface abstraite.

Cette conception permet d’intégrer des clients de vision supplémentaires ou des implémentations personnalisées de l’analyse sans avoir à reconcevoir les autres composants de l’application.

## 11. Exécution des tests

Le projet comprend des tests unitaires pour les différents composants de l’application ainsi que des tests d’intégration pour le client OpenAI.

Les tests sont exécutés à l’aide de l’installation globale de Python.

Pour exécuter l’ensemble des tests depuis le répertoire racine du projet :

```powershell
py -m unittest discover -s tests -v
```

L’option `-v` active le mode détaillé et affiche les résultats individuels des tests.

Les dépendances requises doivent être installées dans l’environnement Python global.

## 12. Limitations

L’application présente plusieurs limitations importantes de fonctionnement.

### Analyse basée sur les captures d’écran

L’agent capture le contenu visible à l’écran au lieu de récupérer directement le contenu de la page depuis Firefox.

Il n’effectue pas les opérations suivantes :

- Lecture du code source HTML d’une page.
- Accès au DOM du navigateur.
- Récupération des éléments masqués d’une page.
- Défilement automatique d’une page.
- Analyse du contenu situé en dehors de la zone visible capturée.

### Exigences relatives à la visibilité de la fenêtre

La totalité de la fenêtre Firefox contenant la page à analyser doit être visible.

Aucune autre fenêtre ne doit la recouvrir, même partiellement.

L’application analyse la région capturée de l’écran et non un document du navigateur pris isolément.

### Lisibilité de l’image

La qualité de l’analyse dépend de plusieurs facteurs :

- Résolution de l’écran.
- Taille du texte.
- Qualité de l’image.
- Visibilité du contenu.
- Contraste et lisibilité.

Le contenu trop petit, masqué ou situé en dehors de la zone visible du navigateur risque de ne pas être interprété correctement.

### Limites des réponses de l’IA

Les réponses générées par l’intelligence artificielle peuvent contenir des erreurs ou des imprécisions.

Les utilisateurs doivent vérifier de manière indépendante les informations techniques importantes et ne doivent pas considérer le contenu généré par l’IA comme une source d’information dont l’exactitude est garantie.

## 13. Confidentialité et sécurité

### Stockage des captures d’écran

L’application enregistre localement les captures d’écran effectuées.

L’emplacement par défaut est défini dans `config.json` :

```json
"viewport_path": "captures/viewport.png"
```

Le paramètre `viewport_path` peut être modifié afin de spécifier un autre emplacement pour les captures d’écran.

La capture d’écran peut contenir toutes les informations visibles dans la zone d’affichage de Firefox.

Les utilisateurs doivent vérifier que l’écran ne contient aucune information sensible ou confidentielle avant de lancer une analyse.

### Transmission des données à l’API d’OpenAI

Lors de l’utilisation du client de vision `openai`, la capture d’écran effectuée est transmise à l’API d’OpenAI à des fins d’analyse.

Cela signifie que les informations visibles sur la capture d’écran peuvent être communiquées à un service externe.

Les utilisateurs doivent consulter les politiques applicables en matière d’utilisation des données et de confidentialité de l’API d’OpenAI avant d’utiliser l’application avec des informations confidentielles.

### Sécurité de la clé API

La clé API OpenAI doit être stockée dans une variable d’environnement.

N’incluez jamais de clés API dans les commits du dépôt ni dans les fichiers de configuration.

### Bonnes pratiques de gestion du dépôt

Avant de publier le dépôt, assurez-vous qu’il ne contient aucun des éléments suivants :

- De véritables clés API.
- Des captures d’écran privées.
- Des données de configuration sensibles.
- Des informations personnelles ou confidentielles.

Le répertoire `captures/` est destiné au stockage local des captures d’écran et ne doit contenir aucune image privée dans les commits d’un dépôt public.

## 14. Licence

Firefox AI Agent est distribué sous la **FoxAgent Shareware License, version 1.0**.

Le Programme N’EST PAS un logiciel gratuit (freeware).

Le droit d’installer et d’utiliser le Programme est subordonné au paiement d’une redevance de licence unique d’un montant minimal de 1,00 USD par utilisateur et par poste de travail.

Chaque compte utilisateur individuel pour lequel le Programme est installé nécessite le paiement d’une redevance de licence distincte.

Chaque ordinateur physique et chaque machine virtuelle sont considérés comme des postes de travail distincts.

La redistribution de la version originale et non modifiée du Programme est autorisée sans paiement ni autorisation préalable de l’Auteur.

Toute modification du code source nécessite le consentement préalable, exprès et écrit de l’Auteur ainsi que le paiement d’une redevance de licence convenue séparément.

La modification du fichier `config.json` est expressément autorisée sans consentement ni paiement supplémentaires.

Les conditions complètes de la licence sont disponibles dans :

```text
LICENSE.md
```

### Auteur

**Grzegorz Dymek – GJP.data**

E-mail : g_dymek@o2.pl

PayPal : https://paypal.me/foxagentai

---

**Firefox AI Agent – Analyseur de la zone visible du navigateur basé sur l’intelligence artificielle**

**FoxAgent Shareware License – Version 1.0**