"""Module de création du parser."""

import re
import sys
from argparse import Action, ArgumentParser, RawDescriptionHelpFormatter, _MutuallyExclusiveGroup  # pyright: ignore[reportPrivateUsage]
from collections.abc import Iterable
from pathlib import Path
from sys import argv
from typing import Any, override

from ._metadata import __homepage__, __version__
from .email import EmailInfo, create_email_info
from .i18n import _
from .logger import Color, Style, VerboseQuiet, as_link, capitalize, colored, logger, set_logger_level
from .people_graph_generation import create_people_and_groups_info
from .tools import ErrorCode, env_no_color_set, fill_dedent


# https://www.geeksforgeeks.org/python/argparse-way-to-include-default-values-in-help/
# https://stackoverflow.com/a/31767666
class CapitalFormatter(RawDescriptionHelpFormatter):
    """Voilà j'aime bien quand mes CLI ont des majuscules dans les messages d'aide."""

    def __init__(self, prog: str, indent_increment: int = 2, max_help_position: int = 24, width: int | None = None) -> None:
        super().__init__(prog, indent_increment, max_help_position, width)

    @override
    def _get_help_string(self, action: Action) -> str | None:
        """Pas partie de l'API public, susceptible de changer hihi."""
        return capitalize(action.help) if action.help else None

    # heureusement que le linter sait faire tout seul les signatures des fonctions......
    @override
    def _format_usage(
        self, usage: str | None, actions: Iterable[Action], groups: Iterable[_MutuallyExclusiveGroup], prefix: str | None
    ) -> str:
        return capitalize(super()._format_usage(usage, actions, groups, prefix))

    @override
    def start_section(self, heading: str | None) -> None:
        if heading:
            heading = capitalize(heading)
        super().start_section(heading)


def _colorize_arguments(text: str) -> str:
    long_pattern = r"(--[\w-]+)"  # tous les textes de la forme `--longue-option`
    for pattern in set(re.findall(long_pattern, text)):
        text = text.replace(pattern, colored(pattern, Color.CYAN, Style.BOLD))
    return text


def _makeParser() -> ArgumentParser:
    """Fabrique et retourne le parser des arguments."""
    parser = ArgumentParser(
        formatter_class=lambda prog: CapitalFormatter(
            prog,
            max_help_position=30,  # Décale le texte vers la droite
        ),
        prog="ronde",
        description=fill_dedent(
            _("""\
            Ce programme permet de générer un tirage de gens à qui offrir
            des cadeaux en prenant en compte un système de contraintes
            complexes.

            Ces tirages peuvent ensuite être affichés, exportés ou envoyés par courriel.
            """)
        ),
    )

    parser.add_argument(
        "--version",
        action="store_true",
        help=_("affiche le numéro de version et termine le programme"),
    )

    verbose_quiet = parser.add_mutually_exclusive_group()
    verbose_quiet.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help=_("mode verbeux"),
    )

    verbose_quiet.add_argument(
        "-q",
        "--quiet",
        action="store_true",
        help=_("mode silencieux"),
    )

    parser.add_argument(
        "-p",
        "--people",
        type=Path,
        help=_("fichier de description des personnes (YAML ou CSV)"),
        metavar=_("FICHIER"),
    )

    parser.add_argument(
        "-e",
        "--email",
        type=Path,
        help=_("""\
            action : Envoie le tirage par courriel aux participant·e·s selon les paramètres
            contenus dans le fichier de configuration du serveur de messagerie
            """),
        metavar=_("FICHIER"),
    )

    parser.add_argument(
        "--test-email",
        action="store_true",
        help=_colorize_arguments(_("modifie le comportement de --email, envoie un courriel de test pour vérifier la configuration")),
    )

    parser.add_argument(
        "-t",
        "--template",
        type=Path,
        help=_("fichier de gabarit du message envoyé par courriel (HTML ou texte)"),
        metavar=_("FICHIER"),
    )

    parser.add_argument(
        "-s",
        "--show",
        help=_("action : Affiche le tirage"),
        action="store_true",
    )

    parser.add_argument(
        "-o",
        "--output",
        type=Path,
        help=_("action : Exporte le tirage dans un fichier"),
        metavar=_("FICHIER"),
    )

    parser.add_argument(
        "--overwrite",
        action="store_true",
        help=_("force l'écriture dans le fichier de sortie"),
    )

    parser.add_argument(
        "--seed",
        help=_("graine aléatoire pour le tirage"),
        metavar=_("GRAINE"),
    )

    # On utilise `replace` pour que `fill_dedent` utilise la bonne largeur de texte
    # (ie (sans les éventuels `%(...)s` en plus ou les `{c("txt")}` d'une f-string) )
    # pour l'affichage. Et c'est moins relou dans la traduction dans les .po aussi.
    epilog = fill_dedent(
        _(
            """\
            L'option --email nécessite qu'un gabarit de courriel soit passé
            avec --template si la connexion n'est pas testée avec --test-email.

            Si l'option --test-email est passée, il faut également passer --email. Un gabarit
            de courriel peut être donné optionnellement avec --template pour s'assurer du rendu.

            Quand la connexion au serveur de messagerie n'est pas testée, il faut nécessairement
            passer le fichier des personnes avec --people ainsi qu'effectuer au
            moins une des trois actions possibles parmi afficher le tirage (--show), l'exporter dans
            un fichier (--output) ou l'envoyer par courriel (--email).

            Pour plus d'information, voir la documentation.
            """
        )
    )

    if not env_no_color_set():
        epilog = _colorize_arguments(epilog)
        epilog = epilog.replace(
            _("voir la documentation"),
            as_link(__homepage__, colored(_("voir la documentation"), Color.BLUE, Style.ITALIC)),
        )
    parser.epilog = epilog

    return parser


class ParserArgs:
    """Structure représentant les données d'entrées après validation.

    Lève une `ValueError` s'il y a un problème.

    ---

    Represent the parser namespace after data validation.

    Raise `ValueError` if anything is wrong.
    """

    class NormalExit(Exception):
        """Le programme doit s'arrêter, sans que cela ne soit véritablement une erreur qui implique cet arrêt."""

        def __init__(self, code: ErrorCode, *args: object) -> None:
            self.code = code
            super().__init__(*args)

    def __init__(self, *, custom_args: list[str] | None = None) -> None:
        parser = _makeParser()

        try:
            args = parser.parse_args(custom_args)  # arguments DIY pour les tests unitaires
        except SystemExit as e:
            logger.debug("argparse SystemExit")  # argparse lève un SystemExit pour `--help` (code 0)
            raise self.NormalExit(ErrorCode.OK if e.code == 0 else ErrorCode.ERROR_ARGPARSE) from None

        set_logger_level(VerboseQuiet(args.verbose, args.quiet))

        if len(argv) == 1:
            parser.print_help(sys.stderr)
            raise self.NormalExit(ErrorCode.ERROR_ARGPARSE)

        if args.version:
            print(__version__)
            raise self.NormalExit(ErrorCode.OK)

        self.email: EmailInfo | None = None
        self.show: bool = args.show
        self.output: Path | None = args.output
        self.seed: Any | None = args.seed

        if args.test_email:
            if not args.email:
                raise ValueError(_("Fichier de configuration du serveur de messagerie manquant pour le test de connexion"))
            if args.people:
                create_people_and_groups_info(args.people, check_email_address=True)

        # Tirage
        else:
            if not (args.output or args.show or args.email):
                raise ValueError(
                    _("""\
                    Effectuer au moins une action parmi afficher, écrire dans un fichier ou
                    envoyer par courriel le résultat du tirage
                    """)
                )

            if args.email and not args.template:
                raise ValueError(_("Fichier de message manquant pour l'envoi des courriels"))
            if not args.email and args.template:
                logger.warning(
                    _("Un fichier de message a été fourni, c'est inutile car aucune action relative aux courriels ne sera effectuée")
                )

            if not args.people:
                raise ValueError(_("Fichier décrivant les personnes manquant"))

            if self.output and self.output.exists() and not args.overwrite:
                raise ValueError(_("Fichier de sortie déjà existant, utiliser '--overwrite' pour l'écraser"))

            try:
                self.people_and_groups = create_people_and_groups_info(args.people, check_email_address=args.email)
            except (ValueError, FileNotFoundError) as e:
                raise ValueError(e) from e

        if args.email:
            try:
                self.email = create_email_info(args.email, args.template, args.test_email)
            except (ValueError, FileNotFoundError) as e:
                raise ValueError(e) from e
