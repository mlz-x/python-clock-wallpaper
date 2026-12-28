
import ctypes
import tkinter as tk

from src.renderer import WallpaperRenderer
from src.wallpaper import attach_to_desktop


def set_dpi_awareness():
    try:
        shcore = ctypes.WinDLL("shcore")

        shcore.SetProcessDpiAwareness.argtypes = [
            ctypes.c_int
        ]

        shcore.SetProcessDpiAwareness.restype = (
            ctypes.c_long
        )

        shcore.SetProcessDpiAwareness(2)

    except Exception:
        try:
            ctypes.windll.user32.SetProcessDPIAware()
        except Exception:
            pass


def main():
    set_dpi_awareness()

    root = tk.Tk()

    renderer = WallpaperRenderer(root)

    def initialise_wallpaper():
        try:
            attach_to_desktop(root)

            print(
                "Desktop wallpaper integration completed."
            )

        except Exception as error:
            print("Desktop integration failed:")
            print(error)

    root.after(
        1000,
        initialise_wallpaper
    )

    root.mainloop()


if __name__ == "__main__":
    main()
