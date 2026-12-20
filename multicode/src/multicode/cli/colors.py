import os
import ctypes

if os.name == "nt":
    kernel32 = ctypes.windll.kernel32
    handle = kernel32.GetStdHandle(-11)
    mode = ctypes.c_ulong()
    if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
        kernel32.SetConsoleMode(handle, mode.value | 0x0004)

ROJO = "\033[38;5;196m"
AZUL = "\033[38;5;27m"
CELESTE = "\033[38;5;39m"  # o 117 si lo prefieres más pastel/claro
VERDE = "\033[38;5;46m"
AMARILLO = "\033[38;5;226m"
ND = "\033[0m"


#print(
#    f"{ROJO}Rojo{ND} | "
#    f"{AZUL}Azul{ND} | "
#    f"{CELESTE}Celeste{ND} | "
#    f"{VERDE}Verde{ND} | "
#    f"{AMARILLO}Amarillo{ND}"
#)