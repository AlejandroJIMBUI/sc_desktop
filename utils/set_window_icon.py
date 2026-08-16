import ctypes
import os
import time

from utils.resource_path import resource_path

# Windows constants
IMAGE_ICON = 1
LR_LOADFROMFILE = 0x00000010
LR_DEFAULTSIZE = 0x00000040
WM_SETICON = 0x0080

ICON_SMALL = 0
ICON_BIG = 1

def set_window_icon(window):
    time.sleep(0.5)

    icon_path = resource_path("assets/icon.ico")

    if not os.path.exists(icon_path):
        print(f"No se encontró el icono: {icon_path}")
        return

    hwnd = ctypes.windll.user32.FindWindowW(None, "SoundCloud Desktop")

    if not hwnd:
        print("No se encontró la ventana")
        return

    # Cargar directamente el archivo .ico
    icon = ctypes.windll.user32.LoadImageW(None, icon_path, IMAGE_ICON, 0, 0, LR_LOADFROMFILE | LR_DEFAULTSIZE)

    if not icon:
        print("No se pudo cargar el icono")
        return

    ctypes.windll.user32.SendMessageW(hwnd, WM_SETICON, ICON_BIG, icon) # Icono grande
    ctypes.windll.user32.SendMessageW(hwnd, WM_SETICON, ICON_SMALL, icon) # Icono pequeño

    # print("Icono aplicado correctamente")