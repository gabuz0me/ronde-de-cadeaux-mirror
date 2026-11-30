<div align=center>

# Ronde de Cadeaux

❖ **Français** ❖ [English](https://framagit.org/gabuzome/ronde-de-cadeaux/-/blob/main/README-en.md) ❖

[![Version](https://img.shields.io/badge/dynamic/toml?url=https%3A%2F%2Fframagit.org%2Fgabuzome%2Fronde-de-cadeaux%2F-%2Fraw%2Fmain%2Fpyproject.toml&query=project.version&label=Version&color=green)](pyproject.toml) [![Version](https://img.shields.io/badge/dynamic/toml?url=https%3A%2F%2Fframagit.org%2Fgabuzome%2Fronde-de-cadeaux%2F-%2Fraw%2Fmain%2Fpyproject.toml&query=project.requires-python&label=Python&color=FFD43B&logo=python&logoColor=FFD43B)](https://www.python.org/) [![PyPI](https://img.shields.io/badge/Download_on-PyPI-3775A9?logo=pypi&color=3775A9&logoSize=auto&logoColor=white)](https://pypi.org/project/ronde-de-cadeaux/)

[![Framagit](https://img.shields.io/badge/Framagit-725794?logo=gitlab&logoColor=FC6D26&logoSize=auto)](https://framagit.org/gabuzome/ronde-de-cadeaux/) [![GitHub](https://img.shields.io/badge/GitHub_mirror-181717?logo=github&logoSize=auto)](https://github.com/gabuz0me/ronde-de-cadeaux-mirror/)

</div>

---

<!--[[[cog from pathlib import Path as P; print(P("docs/tagline.fr.md").read_text(encoding="utf-8").strip()) ]]]-->
**Ronde de Cadeaux** est un outil libre en ligne de commande pour organiser des *Secret Santa* ou *Noël Canadien*, c'est-à-dire un évènement où chaque participant·e pioche au hasard une autre personne et peut recevoir un courriel lui indiquant qui iel devra régaler. Le tirage peut être finement contrôlé par différents mécanismes de contraintes, à savoir les *groupes*, les *listes de rejet* et les *listes d'autorisation*.
<!--[[[end]]] (sum: R3KCwgdp5j)-->

---

##### Table des matières

<!-- shd101wyy.markdown-preview-enhanced | VSCodium -->
<!-- @import "[TOC]" {cmd="toc" depthFrom=2 depthTo=4 orderedList=false} -->
<!-- code_chunk_output -->

- [🤔 Comment qu'on s'en sert ?](#-comment-quon-sen-sert-)
  - [📥 Installation](#-installation)
  - [🧑‍💻 Utilisation](#-utilisation)
    - [🎁 Effectuer un tirage](#-effectuer-un-tirage)
    - [⚙️ Tester la configuration du serveur de messagerie](#️-tester-la-configuration-du-serveur-de-messagerie)
  - [📃 Format des différents fichiers d'entrée](#-format-des-différents-fichiers-dentrée)
    - [😎 Le fichier de description des personnes](#-le-fichier-de-description-des-personnes)
    - [📧 Le fichier de configuration du serveur de messagerie](#-le-fichier-de-configuration-du-serveur-de-messagerie)
    - [💬 Le fichier de gabarit du message envoyé par courriel](#-le-fichier-de-gabarit-du-message-envoyé-par-courriel)
- [🥳 Exemples d'utilisation](#-exemples-dutilisation)
- [🔎 FAQ](#-faq)
- [🤓 Comment contribuer ou aider ?](#-comment-contribuer-ou-aider-)

<!-- /code_chunk_output -->

---

## 🤔 Comment qu'on s'en sert ?

### 📥 Installation

Cet outil est écrit en [Python](https://python.org/), assure-toi d'avoir installé une version **supérieure ou égale à la 3.14**. Ensuite, `ronde-de-cadeaux` s'installe en ligne de commande avec [*pip*](https://pypi.org/project/pip/) ou [*uv*](https://docs.astral.sh/uv/getting-started/installation/) (recommandé, uv s'occupe de télécharger la bonne version de Python).

**Installation avec pip :**

```sh
pip install ronde-de-cadeaux
```

**Installation avec uv :** (recommandé)

```sh
uv tool install ronde-de-cadeaux
```

### 🧑‍💻 Utilisation

Cet outil installe un seul exécutable, `ronde`. Voilà son message d'aide :

<!--[[[cog
import os; os.environ["COLUMNS"]="100";os.environ["NO_COLOR"]="1";
from ronde_de_cadeaux import main; os.environ["RONDE_LANG"]="fr"
print("```");main(["--help"]);print("```")
]]]-->
```
Utilisation : ronde [-h] [--version] [-v | -q] [-p FICHIER] [-e FICHIER] [--test-email]
                    [-t FICHIER] [-s] [-o FICHIER] [--overwrite] [--seed GRAINE]

Ce programme permet de générer un tirage de gens à qui offrir des cadeaux en prenant en compte un
système de contraintes complexes.

Ces tirages peuvent ensuite être affichés, exportés ou envoyés par courriel.

Options :
  -h, --help              Affiche ce message et termine le programme
  --version               Affiche le numéro de version et termine le programme
  -v, --verbose           Mode verbeux
  -q, --quiet             Mode silencieux
  -p, --people FICHIER    Fichier de description des personnes (YAML ou CSV)
  -e, --email FICHIER     Action : Envoie le tirage par courriel aux participant·e·s selon les
                          paramètres contenus dans le fichier de configuration du serveur de
                          messagerie
  --test-email            Modifie le comportement de --email, envoie un courriel de test pour
                          vérifier la configuration
  -t, --template FICHIER  Fichier de gabarit du message envoyé par courriel (HTML ou texte)
  -s, --show              Action : Affiche le tirage
  -o, --output FICHIER    Action : Exporte le tirage dans un fichier
  --overwrite             Force l'écriture dans le fichier de sortie
  --seed GRAINE           Graine aléatoire pour le tirage

L'option --email nécessite qu'un gabarit de courriel soit passé avec --template si la connexion
n'est pas testée avec --test-email.

Si l'option --test-email est passée, il faut également passer --email. Un gabarit de courriel peut
être donné optionnellement avec --template pour s'assurer du rendu.

Quand la connexion au serveur de messagerie n'est pas testée, il faut nécessairement passer le
fichier des personnes avec --people ainsi qu'effectuer au moins une des trois actions possibles
parmi afficher le tirage (--show), l'exporter dans un fichier (--output) ou l'envoyer par courriel
(--email).

Pour plus d'information, voir la documentation.
```
<!--[[[end]]] (sum: rpERXvJtK8) -->

> [!NOTE] Langue
> L'outil essaie de détecter la langue que tu utilises sur ton ordinateur. Pour l'instant, l'outil peut s'afficher en français et en anglais qui est la langue par défaut si une autre langue est détectée.

> [!TIP] Mode verbeux ou silencieux
> Le programme peut afficher plus ou moins de détail sur son fonctionnement, selon qu'on passe `--quiet` ou `--verbose`. Par défaut le programme n'affiche que les avertissements et les erreurs. Si `--verbose` est passé le programme affiche en plus la progression de l'envoi des mails et les succès. si `--quiet` est passé, le programme n'affiche que les erreurs ayant nécessité son arrêt. Il est conseillé de toujours passer `--verbose` pour commencer.

> [!IMPORTANT] Utilisation
> L'outil permet deux actions principales :
> - **[Effectuer un tirage](#-effectuer-un-tirage)**.
> - **[Tester la configuration du serveur de messagerie](#️-tester-la-configuration-du-serveur-de-messagerie)**.

> [!NOTE] Note
> Cet outil utilise trois fichiers de configuration détaillés [plus bas](#-format-des-différents-fichiers-dentrée) qu'on appellera pour faire court dans le reste de ce document :
> - Le *[fichier de description des personnes](#-le-fichier-de-description-des-personnes)*, ou **fichier des personnes**,
> - Le *[fichier de configuration du serveur de messagerie](#-le-fichier-de-configuration-du-serveur-de-messagerie)*, ou **fichier serveur**,
> - Le *[fichier de gabarit du message envoyé par courriel](#-le-fichier-de-gabarit-du-message-envoyé-par-courriel)*, ou **gabarit de courriel**.

#### 🎁 Effectuer un tirage

Pour effectuer un tirage il faut nécessairement fournir le *fichier des personnes*, qui contient à minima leurs noms (et leurs adresses courriel si on envoie le tirage par courriel). Ce fichier est passé avec l'option `--people` et est au format CSV ou YAML.

Ensuite il faut effectuer au moins une des *actions* suivantes :

1. Envoyer un courriel aux participant·e·s en utilisant les options `--email` suivi du *fichier serveur* et `--template` suivi du **gabarit de courriel** aux participant·e·s. Les options relatives à cette *action* sont discutées plus bas.
2. Afficher le tirage dans la console avec l'option `--show`.
3. Écrire le résultat du tirage dans un fichier avec l'option `--output` suivie d'un nom de fichier. Si le fichier existe déjà, une erreur survient mais il est possible de forcer le programme à écraser le fichier avec `--overwrite`

> [!TIP] Déterminisme
> Pour forcer un tirage aléatoire donnant systématiquement les mêmes résultats, il est possible de passer une *graine aléatoire* avec l'argument `--seed`. Cela permet par exemple de ne stocker en clair aucune information sur le tirage, mais d'être capable de le reproduire à l'identique dans le futur.

#### ⚙️ Tester la configuration du serveur de messagerie

Avant d'envoyer un courriel à tout le monde, on peut vouloir s'assurer que

1. l’authentification au serveur de messagerie est correcte et que les courriels s'envoient bien,
2. le *gabarit de courriel* affiche bien ce qu'on voulait (voir plus bas).

Pour ce faire on utilise l'option `--test-email` en plus de l'option `--email`. Cela se connecte aux serveurs de messagerie et envoie un courriel à *l'adresse de test de réception des courriels* (voir plus bas) utilisée pour envoyer les courriels. Si `--template` est passée, le message envoyé est celui du *gabarit de courriel*, formaté avec des valeurs de test.

> [!WARNING] Attention
> Dans ce mode, le programme ne teste que la connexion au serveur de messagerie et si l'envoi de courriels est possible. Si le programme teste systématiquement si les adresses courriel sont valides et si les serveurs existent, il **n'envoie pas de courriel aux participant·e·s**. Il est recommandé de vérifier manuellement que les adresses courriel de tout le monde sont correctes et reçoivent bien les messages avant de procéder à un tirage.

### 📃 Format des différents fichiers d'entrée

#### 😎 Le fichier de description des personnes

Ou plus simplement **fichier des personnes**. Ce fichier peut être écrit au format [YAML](https://yaml.org/) ou [CSV](https://fr.wikipedia.org/wiki/Comma-separated_values). Il est passé en argument avec `--people`.

##### Le format CSV

> [!NOTE] CSV = simplicité
> Ce fichier est la façon la plus simple de réaliser un tirage où tout le monde peut piocher tout le monde, mais il n'offre aucune possibilité de contraintes ni de créer des champs personnalisés pour les personnes (ex. surnom).

Ce type de fichier **doit** se terminer par l'extension `.csv` ou `.txt`, le séparateur est `;`. Voilà un exemple contenu d'un tel fichier (ou voir le [fichier d'exemple](examples/people.csv)) :

```
Alice E ; alice@eci.la ; Alice la pote de Ève
Bob     ;
Caro
Ève     ;              ; Ève la pote d'Alice
```

Ici un tirage au sort sera effectué entre *Alice E*, *Bob*, *Caro* et *Ève*. Chaque ligne représente une personne, commence par l'*appellation* de la personne, son (éventuelle) adresse courriel est indiquée après un point-virgule `;`. D'éventuels commentaires sont insérés après le deuxième `;`, ils n'ont aucune influence sur le tirage.

> [!IMPORTANT] Important
> Le fichier donné en exemple, s'il est valide pour les options `--show` et `--output` ne le sera évidemment pas pour l'option `--email` puisque seule *Alice E* possède une adresse courriel.

> [!NOTE] Note
> Les espaces intermédiaires n'ont aucune influence sur les champs. Si la personne n'a pas d'adresse courriel, un `;` peut être inséré après son nom ou pas. Le fichier suivant est donc strictement équivalent à celui ci dessus :
> ```
> Alice E; alice@eci.la; pote Ève
> Bob
> Caro;
> Ève;;pote d'Alice
> ```

> [!WARNING] Attention
> Chaque personne doit avoir un nom différent.

##### Le format YAML

> [!NOTE] YAML = Flexibilité
> Ce type de fichier est plus "compliqué" à écrire mais il permet d'ajouter des champs supplémentaires (comme le surnom et le nom d'usage) et surtout de modéliser des contraintes.

Ce type de fichier **doit** se terminer par l'extension `.yaml` ou `.yml`.


Un fichier YAML de description consiste en deux dictionnaires (notés avec des deux-points `:`), `people` et `groups` permettant de définir respectivement qui participe et les groupes de gens. Le second dictionnaire est optionnel et son utilité est [décrite plus bas](#les-groupes).

```yaml
# Structure de base de la configuration en YAML
people:
   ...
groups: # optionnel
   ...
```

###### Les gens


Les éléments de `people` sont eux aussi des dictionnaires, la clé étant l'appellation (ou identifiant) d'une personne, et les valeurs des champs décrivant la personne. Par exemple :

```yaml
people:
   Bob:
      display_name: "Robert Trebor"
      nickname: "Bobby"
      email: "robert@trev.or"
```

Les champs `display_name` et `nickname` décrivent respectivement le nom à afficher et le surnom de la personne. Ils sont optionnels et valent par défaut l'identifiant de la personne, ici "Bob". Ces champs servent essentiellement à mettre en forme le message type pour l'envoi des courriels. Le champ `email`, lui aussi optionnel désigne l'adresse courriel de la personne.

> [!WARNING] Attention
> Chaque personne doit avoir une *clé* (ou identifiant) différente. Ce fichier est invalide :
> ```yaml
> people:
>    Bob:
>       ...
>    Bob:
>       ...
> ```

Ce fichier de configuration YAML est similaire à celui au format CSV vu plus haut :

```yaml
people:
   Alice E: # Alice la pote de Ève
      email: "alice@eci.la"
   Bob:
   Caro:
   Ève: # Ève la pote d'Alice
```

> [!WARNING] Attention
> Notons que *Bob*, *Caro* et *Ève* n'ont pas de champs mais sont toujours des clés du dictionnaire `people`. Ils doivent donc avoir des `:` à la fin.

Le format YAML permet d'ajouter des contraintes via les mécanismes de listes d'autorisation via le champ `allowlist` et de listes de rejet via le champ `denylist`. Dans l'exemple suivant :

```yaml
people:
   A:
      allowlist:
      - B
      - C
   B:
      denylist:
      - A
   C:
      allowlist:
      - A
      - B
      denylist:
      - A
   D:
```

- *A* ne peut tirer que *B* ou *C*
- *B* ne peut pas tirer *A*
- *C* peut tirer "*A* et *B* mais pas *A*" donc seulement *B*
- *D* n'a aucune contrainte, il peut tirer tout le monde

Le cas de *C* n'a pas de sens pour le moment : Pourquoi s'embêter à mettre une personne à la fois dans la liste d'autorisation et dans la liste de rejet ? Ce mécanisme prend tout son sens quand on ajoute le concept de groupes.

###### Les groupes

Le champ `groups` est lui aussi un dictionnaire et prend en clé un nom de groupe et en valeur une liste de personnes. Prenons par exemple deux familles, les *Ecila* et les *Trebor*. *Alice E*, *Ève* et *Dorian* font partie de la famille *Ecila* et *Robert*, *Alice T* et *Sarah* de la famille *Trebor*. Supposons que chaque famille fait déjà une *ronde de cadeaux* dans son coin et souhaite faire un tirage de sorte qu'une personne d'une famille ne puisse pas tirer quelqu'un·e de sa propre famille pour éviter un cas où une personne doit offrir un cadeaux deux fois à la même personne. Maintenant supposons que *Dorian* ne connaisse pas très bien *Alice T* et qu'on souhaite faire en sorte qu'il ne puisse pas la tirer. Tout ceci est facilement modélisable, par exemple comme ceci :

```yaml
people:
   # Famille Ecila
   Alice E:
      denylist: [Ecila]
   Ève:
      denylist: [Ecila]
   Dorian:
      denylist: [Ecila, Alice T] # Dorian ne peut tirer personne de sa famille ni `Alice T`

   # Famille Trebor
   Robert:
      denylist: [Trebor]
   Alice T:
      denylist: [Trebor]
   Sarah:
      allowlist: [Ecila] # Ici c'est équivalent à mettre "Trebor" dans sa denylist

groups:
   Ecila: [Alice E, Ève, Dorian]
   Trebor: [Robert, Alice T, Sarah]
```

En effet ici, dans `groups` on définit deux groupes, les familles *Trebor* et *Ecila*, et dans les `allowlist` et `denylist` des personnes on ajoute ces contraintes.

> [!TIP] Astuce
> Notons qu'en YAML les listes peuvent être définies avec la syntaxe de liste à puce et celle utilisant des crochets, voir les deux précédents exemples.

> [!IMPORTANT] Résumé des contraintes
> - Les **personnes** définies dans `people` peuvent avoir des champs `allowlist` et `denylist`.
> - Chacun de ces champs est une liste contenant les identifiants de **personnes** ou de **groupe**.
> - Les **groupes** définis dans `groups` contiennent une liste de **personnes** ou de **groupes**.
> - Par défaut, si une **personne** n'a pas de `allowlist`, on considère qu'elle peut tirer tout le monde.
> - L'ensemble des **personnes** qu'une **personne** peut tirer est définie comme l'ensemble des gens contenus dans sa `allowlist` (ou voir règle précédente) moins l'ensemble des gens contenus dans sa `denylist`.

> [!NOTE] Note
> Voir le [fichier donné en exemple](examples/people.yaml) pour un exemple complexe d'architecture de groupes et de personnes.

#### 📧 Le fichier de configuration du serveur de messagerie

Ou **fichier serveur**. C'est un fichier au format YAML. Il est passé avec l'argument `--email`. Il est structuré comme suit :

- **`smtp`** : (Bloc des paramètres du serveur SMTP)
  - **`hostname`** (*chaîne*) : Adresse du serveur SMTP, obligatoire.
  - **`port`** (*entier*) : Port du serveur SMTP, optionnel et vaut *587* par défaut.
  - **`username`** (*chaîne*) : Identifiant de connexion SMTP, obligatoire.
  - **`password`** (*chaîne*) : Mot de passe pour la connexion SMTP, optionnel. S'il n'est pas fourni, le programme utilise comme valeur par ordre de priorité :
    - La [variable d'environnement](https://fr.wikipedia.org/wiki/Variable_d%27environnement) `$RONDE_PASSWORD_SMTP`,
    - Une valeur demandée interactivement à l'utilisateurice.
- **`imap`** : (Bloc des paramètres du serveur IMAP, optionnel et prend les valeurs du bloc SMTP par défaut)
  - **`hostname`** (*chaîne*) : Adresse du serveur IMAP, optionnelle et vaut `smtp.hostname` par défaut.
  - **`port`** (*entier*) : Port du serveur IMAP, optionnel et vaut *143* par défaut.
  - **`sent_folder`** (*chaîne*) : Nom du dossier des courriels envoyés, optionnel et vaut *"Sent"* par défaut.
  - **`username`** (*chaîne*) : Identifiant de connexion IMAP, optionnel et vaut `smtp.username` par défaut.
  - **`password`** (*chaîne* ou *booléen*) : Mot de passe pour la connexion IMAP, optionnel.
    - S'il n'est pas fourni, ou que sa valeur est `false`, le programme utilise comme valeur par ordre de priorité :
      - La [variable d'environnement](https://fr.wikipedia.org/wiki/Variable_d%27environnement) `$RONDE_PASSWORD_IMAP`,
      - La valeur déjà résolue de `smtp.password`.
    - Si la valeur est `true`, une valeur est demandée interactivement à l'utilisateurice.
- **`from_email`** (*chaîne*) : Adresse courriel expéditrice, optionnelle et vaut `username` par défaut.
- **`from_name`** (*chaîne*) : Nom associé à l'adresse courriel expéditrice, optionnel et vaut `username` par défaut.
- **`test_to_email`** (*chaîne*) : Adresse courriel pour recevoir les courriels lors de la vérification de la connexion au serveur de messagerie. Optionnelle et vaut `from_email` par défaut.
- **`copy_to_sent_folder`** (*booléen*) : Est-ce que le courriel envoyé doit également être copié dans le dossier des courriels envoyés, optionnel, `true` par défaut.
- **`body_text_format`** (*chaîne*) : Formatage du *fichier de configuration du serveur de messagerie*, à valeur dans {*"auto"*, *"txt"* ou *"html"*}. Un courriel peut en effet être un texte pur ou bien un document au format HTML. Par défaut vaut *"auto"*, ce qui laisse le programme déduire le formatage à utiliser selon l'extension du fichier. (Il y a très peu de raisons de vouloir toucher à ce paramètre.)

> [!TIP] Astuce
> Un fichier exhaustif est [donné en exemple](examples/config.yaml) ; un exemple d'utilisation avancé est [donné plus bas](#tester-la-connexion-au-serveur-de-messagerie).

> [!NOTE] En pratique
> Un fichier serveur nécessite rarement d'utiliser tous les champs ; un fichier serveur « classique », avec des serveurs de messageries SMTP et IMAP « classiques » et une adresse courriel expéditrice maison pour faire joli pourrait ressembler à :
> ```yaml
> smtp:
>    hostname: "myemailserver.org"
>    username: "user"
> from_email: "main.innocente@myemailserver.net"
> from_name: "La Main Innocente"
> ```
> Et si tu ne peux pas obtenir d'[alias courriel](https://fr.wikipedia.org/wiki/Alias_(adresse_%C3%A9lectronique)), les deux dernières lignes sont facultatives, rendant le fichier très petit.

> [!WARNING] Attention
> Ce programme se connecte au serveur de messagerie en *STARTTLS*. Ce protocole n'est pas supporté par tous les serveurs de messagerie. En pratique, la plupart des services permettent au moins d'utiliser un *mot de passe d'application* pour pouvoir se connecter en STARTTLS :
> - [Google / GMail](https://support.google.com/mail/answer/185833)
> - [Microsoft / Outlook](https://support.microsoft.com/accounts-billing/manage/how-to-get-and-use-app-passwords)
> - [Apple / iCloud](https://support.apple.com/102654)
> Évidemment, je ne peux que vous conseiller de sortir (définitivement) de l'écosystème des GAFAM et d'[utiliser d'autres services de messagerie](https://degooglisons-internet.org/alternatives/emails/). 😉

#### 💬 Le fichier de gabarit du message envoyé par courriel

Ou **gabarit de courriel**. Il est obligatoire pour l'envoi des courriels. Il est passé en argument avec `--template`. C'est un modèle ou gabarit (*template*) dont certains champs vont être automatiquement remplacés par les informations concernant cellui qui offre et cellui qui reçoit.

Ce message peut être au format texte brut ou HTML. Le format est déduit par défaut via l'extension du fichier (`.txt` ou `.html`).

Voici le contenu du fichier de gabarit de courriel [donné en exemple](examples/message.html):
<!--[[[cog
from pathlib import Path
print(f'```html\n{Path("examples/message.html").read_text(encoding="utf-8")}\n```')
]]]-->
```html
{gifter_name}, cette année tu feras un cadeau à…


Salut {gifter_nickname} !<br><br>

La personne qui t'a été attribuée lors du tirage est <b>{giftee_name}</b> !!
Il te faudra donc fabriquer un petit quelque chose pour {giftee_nickname} 😃<br><br>

On se voit au chalet le 13/12 pour l'ouverture.<br><br>

Gros bisous,<br>
La Main Innocente du Tirage<br><br>
```
<!--[[[end]]] (sum: jUy7w6Atkq) -->

La première ligne définit le sujet du message, les autres le corps du message. Il peut y avoir des lignes blanches entre les deux parties, cela ne fait aucune différence.

Les remplacements par personnes seront fait comme suit, sur la base des informations des personnes :

| Champ | Valeur |
|---|---|
| `{from_email}` | Adresse courriel expéditrice |
| `{from_name}` | Nom associé à l'adresse expéditrice |
| `{gifter_id}` | Identifiant de la personne qui reçoit le courriel |
| `{gifter_name}` | Nom de la personne qui reçoit le courriel |
| `{gifter_nickname}` | Surnom de la personne qui reçoit le message |
| `{gifter_email}` | Adresse courriel de la personne qui reçoit le courriel |
| `{giftee_id}` | Identifiant de la personne tirée au sort |
| `{giftee_name}` | Nom de la personne tirée au sort |
| `{giftee_nickname}` | Surnom de la personne qui reçoit le message |
| `{giftee_email}` | Adresse courriel de la personne tirée au sort |

> [!NOTE] En pratique
> Généralement seuls les champs `gifter_name`, `gifter_nickname`, `giftee_name` et `giftee_nickname` sont utiles, mais le reste est disponible si besoin.

> [!TIP] Exemple
> Soit le *fichier des personnes* suivants :
> 
> ```yaml
> people:
>    Alice E:
>       nickname: "Lili"
>       email: ...
>    Bob:
>       display_name: "Robert"
>       nickname: "Bobby"
>       email: ...
> ```
> Si *Bob* a tiré *Alice E* et qu'on utilise le **gabarit de courriel** précédent, il recevra le message suivant :
> <!--- Ma plus grande œuvre ici : -->
> <!--[[[cog from pathlib import Path as p;from ronde_de_cadeaux.email import PersonTuple as P,format_message_people as f;t=p("examples/message.html").read_text(encoding="utf-8");a,b=P("","Robert","Bobby"),P("","Alice E","Lili");print(f"> ```html\n> {'\n> '.join(f(a,b,t).split('\n'))}\n> ```");]]]-->
> ```html
> Robert, cette année tu feras un cadeau à…
> 
> 
> Salut Bobby !<br><br>
> 
> La personne qui t'a été attribuée lors du tirage est <b>Alice E</b> !!
> Il te faudra donc fabriquer un petit quelque chose pour Lili 😃<br><br>
> 
> On se voit au chalet le 13/12 pour l'ouverture.<br><br>
> 
> Gros bisous,<br>
> La Main Innocente du Tirage<br><br>
> ```
<!--[[[end]]] (sum: /HQAG2vrnK) -->

> [!IMPORTANT] Important
> Si ce fichier est passé en option lors du **test de l'envoi des courriels** (avec `--test-email`), un courriel utilisant ce gabarit est envoyé à l'adresse expéditrice avec des valeurs génériques pour les champs à remplacer.

## 🥳 Exemples d'utilisation

##### Effectuer un tirage
Effectuer un tirage avec les données fournies en exemple avec la graine aléatoire `jaaj42`, les exporter dans un fichier `tirage.txt` qui existait déjà et afficher ce tirage dans la console :

<!--[[[cog
from ronde_de_cadeaux import main
cmd = "--seed jaaj42 -p examples/people.yaml -s"
print(f"```sh\nronde --verbose {cmd} -o tirage.txt --overwrite");main(cmd.split());print("```")
]]]-->
```sh
ronde --verbose --seed jaaj42 -p examples/people.yaml -s -o tirage.txt --overwrite
      Alicia → Isobel Bar
  Isobel Bar → Dave Foo
    Dave Foo → Henry Bar
   Henry Bar → Cärolina
    Cärolina → Eve Bar
     Eve Bar → Linda Qux
   Linda Qux → Gulliver Bar
Gulliver Bar → Nick Qux
    Nick Qux → Flora Bar
   Flora Bar → Jack Baz
    Jack Baz → Bœbélius
    Bœbélius → Mark Qux
    Mark Qux → Alicia
```
<!--[[[end]]] (sum: J9R0EHJR6T) -->

Tu peux essayer la commande, normalement tu devrais avoir exactement le même résultat !

##### Tester la connexion au serveur de messagerie

Voilà un cas un peu particulier mais qui pourrait arriver : J'ai une adresse courriel principale, et j'ai créé un [alias](https://fr.wikipedia.org/wiki/Alias_(adresse_%C3%A9lectronique)) pour avoir un nom rigolo affiché lors de l'envoi des courriels. Sauf qu'avec mon alias, je ne peux qu'envoyer des courriels, pas les recevoir... Je vais créer un *fichier de configuration du serveur de messagerie* qui ressemble à ça :

```yaml
smtp:
  hostname: "myemailserver.org"
  username: "user"
from_email: "main.innocente@myemailserver.org"
from_name: "La Main Innocente"
test_to_email: "user@myemailserver.org"
...
```

Maintenant, je teste la connexion au serveur de messagerie avec :

```sh
ronde --verbose -e examples/config.yaml -t examples/message.html --test-email 
```

Si tout se passe bien, sur mon adresse perso utilisée pour le test (`user@myemailserver.net`) je dois recevoir un courriel de la part de *La Main Innocente* (`main.innocente@myemailserver.org`), formaté selon le gabarit `examples/message.html`. C'est quand même plus rigolo de recevoir des courriels comme ça, non ? 🙃

##### Envoyer le tirage par courriel

Maintenant que je sais que je peux me connecter et que j'ai fait deux/trois tirages en local pour voir comment ça marche, je décide d'envoyer le tirage aux participant·e·s : J'enlève juste `--test-email`. L'option `--verbose` te permet de voir une barre de progression à mesure que les mails sont envoyés :

```sh
ronde --verbose -e examples/config.yaml -t examples/message.html
```

Plus qu'à trouver un petit quelque chose à fabriquer maintenant 😄

## 🔎 FAQ

> Pourquoi j'utiliserais un outil chelou en ligne de commande comme ça plutôt qu'un site tout fait qui s'occupe de tout ?

Bonne question, voilà des pistes de réflexions en vrac :

- Tu ne donnes pas tes données personnelles ni celles de tes proches à un tiers dont tu en ignores l'usage...
- Les sites ne gèrent pas (tous) un système de contrainte comme celui proposé qui permet de faire des tirages complexes, s'assurant par exemple que les couples ne se tirent pas entre eux, que les enfants ne puissent pas tirer d'adultes de la famille trop éloignée, tout ça.
- C'est stylé la ligne de commande en vrai, non ?
- Logiciel libre ! 😎

> Ça m'a l'air un peu compliqué tout ça, moi j'ai juste un groupe de potes sans contraintes particulières...

Le [format CSV](#le-format-csv) est parfait pour ce genre de cas 😉

> Je veux faire un tirage pour ma famille de manière à ce que les adultes se tirent entre eux et les enfants entre eux, comment je fais ?

Cet outil génère un cycle hamiltonien, c'est à dire une boucle unique qui passe une seule fois par toutes les personnes impliquées. Dans le cas proposé là, l'outil ne trouvera aucune solution et affichera un message d'erreur. En effet la solution serait d'avoir deux cycles, un pour les adultes et un pour les enfants. Dans ce cas, il faudra faire deux tirages. Plus généralement, si il y a $N$ sous-groupes qui n'interagissent pas les uns avec les autres, il faudra faire au moins $N$ tirages.

La possibilité de permettre à l'outil de générer le nombre minimal de cycles hamiltoniens est en cours de réflexion, mais c'est un problème difficile qui n'a peut-être pas énormément de cas d'usage réels.

> [!WARNING] Attention
> Pour résumer, le programme ne peut pas (encore ?) générer un tirage qui engendrerait plusieurs boucles entre les gens.

> Je ne peux pas changer la langue de mon ordinateur, je souhaite forcer la langue d'affichage. À l'aide !

Tu peux utiliser la [variable d'environnement](https://fr.wikipedia.org/wiki/Variable_d%27environnement) `RONDE_LANG` pour ce faire. Elle peut valoir `fr` ou `en`, toute autre valeur engendrera le comportement par défaut, à savoir afficher en anglais. Par exemple :

```sh
RONDE_LANG=fr ronde ... # Gnunux
```

```powershell
$env:RONDE_LANG='fr' # Windows Powershell
```

> Moi j'déteste la couleur ~~et la démocratie~~. Ou je suis dans un environnement qui ne permet pas d'utiliser les [séquences d'échappement ANSI relatives à la couleur](https://en.wikipedia.org/wiki/ANSI_escape_code#Colors). Que faire ?

Le programme respecte la [convention `NO_COLOR`](https://no-color.org/). Il suffit donc de donner à la variable d'environnement `NO_COLOR` une valeur différente de 0.

## 🤓 Comment contribuer ou aider ?

##### Aider le projet

Déjà il n'y a pas besoin de savoir développer pour contribuer : tous les retours sont les bienvenus, que ce soient les problèmes ou les idées d'améliorations. Pour faire un retour, contacte-moi par courriel ou mieux, si tu as un compte framagit, [crée un ticket](https://framagit.org/gabuzome/ronde-de-cadeaux/-/issues/new).

##### Si tu veux vraiment dev, [regarde ici](CONTRIBUTING.md) 🙂

> [!IMPORTANT] ❤️
> Si vraiment tu as envie de donner de la bonne THUNE pour ce projet, déjà incroyable et merci, mais je n'en ai pas besoin donc donne plutôt aux associations qui œuvrent pour des causes justes, au hasard la [LPO 🐦](https://www.lpo.fr/), [La Quadrature du Net 🥧](https://www.laquadrature.net/), [Amnesty International 🕯️](https://www.amnesty.org/) ou l'[Association France Palestine Solidarité 🍉](https://www.france-palestine.org/)...

---

Ce projet est la continuation du projet [ronde-de-cadeaux originel](https://framagit.org/bertille-ddp/ronde-de-cadeaux).