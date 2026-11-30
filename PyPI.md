<div align=center>

# Ronde de Cadeaux

[![Version](https://img.shields.io/badge/dynamic/toml?url=https%3A%2F%2Fframagit.org%2Fgabuzome%2Fronde-de-cadeaux%2F-%2Fraw%2Fmain%2Fpyproject.toml&query=project.version&label=Version&color=green)](pyproject.toml) [![Version](https://img.shields.io/badge/dynamic/toml?url=https%3A%2F%2Fframagit.org%2Fgabuzome%2Fronde-de-cadeaux%2F-%2Fraw%2Fmain%2Fpyproject.toml&query=project.requires-python&label=Python&color=FFD43B&logo=python&logoColor=FFD43B)](https://www.python.org/) [![PyPI](https://img.shields.io/badge/Download_on-PyPI-3775A9?logo=pypi&color=3775A9&logoSize=auto&logoColor=white)](https://pypi.org/project/ronde-de-cadeaux/)

[![Framagit](https://img.shields.io/badge/Framagit-725794?logo=gitlab&logoColor=FC6D26&logoSize=auto)](https://framagit.org/gabuzome/ronde-de-cadeaux/) [![GitHub](https://img.shields.io/badge/GitHub_mirror-181717?logo=github&logoSize=auto)](https://github.com/gabuz0me/ronde-de-cadeaux-mirror/)

❖ [Français](https://framagit.org/gabuzome/ronde-de-cadeaux/-/blob/main/README.md) ❖ [English](https://framagit.org/gabuzome/ronde-de-cadeaux/-/blob/main/README-en.md) ❖


#### ➡️ [Documentation](https://framagit.org/gabuzome/ronde-de-cadeaux/) ⬅️

</div>

---

<div align="center">
  <br>
  <img src="https://raw.githubusercontent.com/gabuz0me/ronde-de-cadeaux-mirror/refs/heads/main/images/en.png" height="30" alt="EN"/>
</div>

<!--[[[cog from pathlib import Path as P; print(P("docs/tagline.en.md").read_text(encoding="utf-8").strip()) ]]]-->
**Ronde de Cadeaux** (*gift round*) is an open-source command line interface tool to organize *Secret Santa* events, where participants are randomly assigned a person to gift and can be notified by email of whom they have drawn. The draw can be finely controlled using constraints, such as *groups*, *denylists* or *allowlists*.
<!--[[[end]]] (sum: omPXggmkPp)-->

<!--[[[cog
import os; os.environ["COLUMNS"]="80";os.environ["NO_COLOR"]="1";
from ronde_de_cadeaux import main; os.environ["RONDE_LANG"]="en"
print("```");main(["--help"]);print("```")
]]]-->
```
Usage: ronde [-h] [--version] [-v | -q] [-p FILE] [-e FILE] [--test-email]
             [-t FILE] [-s] [-o FILE] [--overwrite] [--seed SEED]

This program generates random draws for secret gifting cycles, allowing complex
constraints.

These draws can be shown, exported or sent by email to the participants.

Options:
  -h, --help           Show this help message and exit
  --version            Show the program version and exit
  -v, --verbose        Verbose mode
  -q, --quiet          Quiet mode
  -p, --people FILE    People description file (YAML or CSV)
  -e, --email FILE     Action: Send the draw by email to the participants
                       using the settings defined in the email server
                       configuration file
  --test-email         Change the behaviour of --email: send a test email to
                       check the configuration
  -t, --template FILE  Template message file for the email (HTML or text)
  -s, --show           Action: Show the draw
  -o, --output FILE    Action: Export the draw in a file
  --overwrite          Overwrite the output file
  --seed SEED          Random seed for the draw

The --email option requires an email template to be passed via --template,
unless the connection is being tested with --test-email.

If --test-email is passed, --email must be passed too. An email template can
also be passed using --template to check the final email formatting.

When not testing the email server configuration, the people file must be passed
using --people, and at least one of the following three actions must be
performed: showing the draw (--show), writing it to a file (--output), or
sending it by email (--email).

For more information, see the documentation.
```
<!--[[[end]]] (sum: leuo3aOX4E)-->

---

<div align="center">
  <br>
  <img src="https://raw.githubusercontent.com/gabuz0me/ronde-de-cadeaux-mirror/refs/heads/main/images/fr.png" height="30" alt="FR"/>
</div>

<!--[[[cog from pathlib import Path as P; print(P("docs/tagline.fr.md").read_text(encoding="utf-8").strip()) ]]]-->
**Ronde de Cadeaux** est un outil libre en ligne de commande pour organiser des *Secret Santa* ou *Noël Canadien*, c'est-à-dire un évènement où chaque participant·e pioche au hasard une autre personne et peut recevoir un courriel lui indiquant qui iel devra régaler. Le tirage peut être finement contrôlé par différents mécanismes de contraintes, à savoir les *groupes*, les *listes de rejet* et les *listes d'autorisation*.
<!--[[[end]]] (sum: R3KCwgdp5j)-->

<!--[[[cog
import os; os.environ["COLUMNS"]="80";os.environ["NO_COLOR"]="1";
from ronde_de_cadeaux import main; os.environ["RONDE_LANG"]="fr"
print("```");main(["--help"]);print("```")
]]]-->
```
Utilisation : ronde [-h] [--version] [-v | -q] [-p FICHIER] [-e FICHIER]
                    [--test-email] [-t FICHIER] [-s] [-o FICHIER]
                    [--overwrite] [--seed GRAINE]

Ce programme permet de générer un tirage de gens à qui offrir des cadeaux en
prenant en compte un système de contraintes complexes.

Ces tirages peuvent ensuite être affichés, exportés ou envoyés par courriel.

Options :
  -h, --help              Affiche ce message et termine le programme
  --version               Affiche le numéro de version et termine le programme
  -v, --verbose           Mode verbeux
  -q, --quiet             Mode silencieux
  -p, --people FICHIER    Fichier de description des personnes (YAML ou CSV)
  -e, --email FICHIER     Action : Envoie le tirage par courriel aux
                          participant·e·s selon les paramètres contenus dans
                          le fichier de configuration du serveur de messagerie
  --test-email            Modifie le comportement de --email, envoie un
                          courriel de test pour vérifier la configuration
  -t, --template FICHIER  Fichier de gabarit du message envoyé par courriel
                          (HTML ou texte)
  -s, --show              Action : Affiche le tirage
  -o, --output FICHIER    Action : Exporte le tirage dans un fichier
  --overwrite             Force l'écriture dans le fichier de sortie
  --seed GRAINE           Graine aléatoire pour le tirage

L'option --email nécessite qu'un gabarit de courriel soit passé avec --template
si la connexion n'est pas testée avec --test-email.

Si l'option --test-email est passée, il faut également passer --email. Un
gabarit de courriel peut être donné optionnellement avec --template pour
s'assurer du rendu.

Quand la connexion au serveur de messagerie n'est pas testée, il faut
nécessairement passer le fichier des personnes avec --people ainsi qu'effectuer
au moins une des trois actions possibles parmi afficher le tirage (--show),
l'exporter dans un fichier (--output) ou l'envoyer par courriel (--email).

Pour plus d'information, voir la documentation.
```
<!--[[[end]]] (sum: PsJNJHUl8r)-->

---

<div align="center">

#### ➡️ [Documentation](https://framagit.org/gabuzome/ronde-de-cadeaux/) ⬅️

</div>