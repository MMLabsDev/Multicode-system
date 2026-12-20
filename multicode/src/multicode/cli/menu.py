from multicode.cli.tables import crear_tabla
from multicode.cli.colors import ROJO, AZUL, AMARILLO, VERDE, CELESTE, ND

LOGO = fr""" {AMARILLO}  *                 *                                *            *
{AZUL}███╗   ███╗███╗   ███╗{CELESTE}██╗      █████╗ ██████╗ ███████╗{AZUL}    ___
{AZUL}████╗ ████║████╗ ████║{CELESTE}██║{AMARILLO}*{CELESTE}    ██╔══██╗██╔══██╗██╔════╝{AZUL}  _|___|_{AMARILLO}     *     *
{AZUL}██╔████╔██║██╔████╔██║{CELESTE}██║     ███████║██████╔╝███████╗{ND}   (o o)
{AZUL}██║╚██╔╝██║██║╚██╔╝██║{CELESTE}██║     ██╔══██║██╔══██╗╚════██║{ND}  (  >  )
{AZUL}██║ ╚═╝ ██║██║ ╚═╝ ██║{CELESTE}███████╗██║  ██║██████╔╝███████║{ND} /(  :  )\{AMARILLO}   *          *
{AZUL}╚═╝     ╚═╝╚═╝     ╚═╝{CELESTE}╚══════╝╚═╝  ╚═╝╚═════╝ ╚══════╝{ND}(    :    )
{AMARILLO}*             *              *                     *   {ND}(_______)
{AZUL}──────────────────────────────────────────────────────
        {CELESTE}MULTICODE-SYSTEM{ND} • {VERDE}Especial edition{ND}   {AMARILLO}*                *
              by {AZUL}M.MLabs.Dev{ND}{AMARILLO}  *                      *
    {AMARILLO}*                       {ROJO}MERRY CHRISTMAS!{AMARILLO}                *        *
{AZUL}──────────────────────────────────────────────────────{CELESTE}
"""


def menu() -> str:
    """Muestra el logo y la tabla de opciones, y devuelve la selección del usuario."""
    print(LOGO)
    crear_tabla(OPCIONES_PRINCIPALES)
    return input("\n > ")
