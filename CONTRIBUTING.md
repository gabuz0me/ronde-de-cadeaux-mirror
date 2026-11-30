# Contribuer

> [!WARNING] Parce que c'est nootre projeeeeeeet
> En vérité cette page n'est pas exhaustive et est susceptible de contenir des informations périmées ; en fait c'est surtout pour documenter vaguement les outils que j'utilise, je ne sais pas si des gens vont jamais lire ça.

## Je veux absolument coder en fait

> [!TIP] Astuce
> Le plus simple est d'utiliser [Visual Studio Code](https://code.visualstudio.com/) (ou mieux [VSCodium](https://vscodium.com/) ❤️) : un `.vscode/` existe pour simplifier le lancement des tests, le debug, le lancements d'outils et de tâches, la traduction, etc.

### Installation en mode développement

Si tu veux absolument développer il te faudra cloner le projet avec [`git`](https://git-scm.com/) :

```sh
# En ssh
git clone git@framagit.org:gabuzome/ronde-de-cadeaux.git ronde_de_cadeaux/
# En HTTPS
git clone https://framagit.org/gabuzome/ronde-de-cadeaux.git ronde_de_cadeaux/

cd ronde_de_cadeaux/
```

Pour le dev on utilise `uv` (Flemme d'écrire la doc avec `pip`, ça marche quand même cela dit).

```sh
uv sync
```

Une fois l'environnement activé dans le terminal, l'exécutable `ronde` prend en compte les modifications en temps réel.

### Modifier le code

Avant de faire une merge request, n'hésite pas à créer des tests unitaires pour t'assurer que tout fonctionne. Et il te faudra lancer tous les autres tests unitaires pour s'assurer de n'avoir rien cassé :

```sh
python -m unittest discover -s tests
```

Il faudra aussi valider le code avec [`basedpyright`](https://docs.basedpyright.com/latest/) et [`ruff`](https://docs.astral.sh/ruff/), qu'on peut facilement installer avec :

```sh
uv sync --group quality

# Formatage et validation
ruff check --select I --fix # S'assurer que tous les imports sont triés alphabétiquement
ruff format # Formatter le code
basedpyright # S'assurer que le static type checker ne détecte aucune anomalie
```

<!-- Logos CC BY-SA 4.0 @psergiojr found on https://github.com/VSCodium/icons -->
> [!NOTE] VSCodium le S
> Encore une fois le mieux c'est de vérifier en temps réel où en est le projet avec <img src="https://raw.githubusercontent.com/VSCodium/icons/refs/heads/main/icons/linux/circle1/blue1/paulo22s.png" height="12"> VSCodium <img src="https://raw.githubusercontent.com/VSCodium/icons/refs/heads/main/icons/linux/circle1/blue1/paulo22s.png" height="12"> ou autre parce que c'est quand même vachement pratique et que j'ai fait le projet avec ça donc les outils sont là voilà.

### Traduire le projet (i18n)

Le programme utilise [`pybabel`](https://babel.pocoo.org/en/latest/) qui fonctionne avec [`gettext`](https://www.gnu.org/software/gettext/). Dans le dossier de [locale](ronde_de_cadeaux/locale/) il y a le .pot et les .po. Si tu ajoutes des chaînes de caractère, il faut extraire et mettre à jour ces fichiers. Le build du projet vérifie qu'aucune chaîne n'est fuzzy. Les tâches définies dans le `.vscode` aident à ces étapes.

### Les messages dans les Readme

Des bouts de Readme sont générés automatiquement avec [`cog`](https://cog.readthedocs.io/). C'est à dire que les Readmes contiennent du code exécuté par `cog`, notamment pour l'affichage du message d'aide de la CLI. Quand il y a des modifications ce ce qui pourrait être affiché, il faut lancer la tâche VS Code / VSCodium "*Cog the readmes!*" , ou à la main `uv run cog -r -P -c *.md"`. Par exemple, les *taglines* du projet sont écrites dans [`docs/tagline.<lang>.md`](docs/)

> [!TIP] Astuce
> La tâche "*Babel n' Cog*" lance les opérations relatives à l'i18n et lance cog ensuite.

### TODO

*Notes pour moi-même, par ordre de priorité :*

- [ ] Traduire le Readme en anglais 🫣
- [ ] `--email` qui pourrait aussi prendre une adresse courriel à la place du fichier serveur, le serveur étant déduit du domaine de l'adresse ?
- [ ] Faire de la GUI ?? (Le nom GUIrlande de cadeaux est trop beau pour passer à côté de ça en fait)
- [ ] Résoudre le problème de la couverture minimale du graphe par des cycles hamiltoniens ? (Flemme, autant faire $N$ tirages ?)
- [ ] Traduire le projet dans plus de langues, faire marcher le réseau des gens kissikonaissent