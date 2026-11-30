<div align=center>

# Ronde de Cadeaux

❖ [Français](https://framagit.org/gabuzome/ronde-de-cadeaux/-/blob/main/README.md) ❖ **English** ❖

</div>

---

<!--[[[cog from pathlib import Path as P; print(P("docs/tagline.en.md").read_text(encoding="utf-8").strip()) ]]]-->
**Ronde de Cadeaux** (*gift round*) is an open-source command line interface tool to organize *Secret Santa* events, where participants are randomly assigned a person to gift and can be notified by email of whom they have drawn. The draw can be finely controlled using constraints, such as *groups*, *denylists* or *allowlists*.
<!--[[[end]]] (sum: omPXggmkPp)-->

<!--[[[cog
import os; os.environ["COLUMNS"]="100";os.environ["NO_COLOR"]="1";
from ronde_de_cadeaux import main; os.environ["RONDE_LANG"]="en"
print("```");main(["--help"]);print("```")
]]]-->
```
Usage: ronde [-h] [--version] [-v | -q] [-p FILE] [-e FILE] [--test-email] [-t FILE] [-s]
             [-o FILE] [--overwrite] [--seed SEED]

This program generates random draws for secret gifting cycles, allowing complex constraints.

These draws can be shown, exported or sent by email to the participants.

Options:
  -h, --help           Show this help message and exit
  --version            Show the program version and exit
  -v, --verbose        Verbose mode
  -q, --quiet          Quiet mode
  -p, --people FILE    People description file (YAML or CSV)
  -e, --email FILE     Action: Send the draw by email to the participants using the settings
                       defined in the email server configuration file
  --test-email         Change the behaviour of --email: send a test email to check the
                       configuration
  -t, --template FILE  Template message file for the email (HTML or text)
  -s, --show           Action: Show the draw
  -o, --output FILE    Action: Export the draw in a file
  --overwrite          Overwrite the output file
  --seed SEED          Random seed for the draw

The --email option requires an email template to be passed via --template, unless the connection is
being tested with --test-email.

If --test-email is passed, --email must be passed too. An email template can also be passed using
--template to check the final email formatting.

When not testing the email server configuration, the people file must be passed using --people, and
at least one of the following three actions must be performed: showing the draw (--show), writing it
to a file (--output), or sending it by email (--email).

For more information, see the documentation.
```
<!--[[[end]]] (sum: rgHUUcotpY)  -->

> [!WARNING] On Translation
> For now this Readme is not translated in English. This is something that **will happen**, worry not, but it is not done yet.