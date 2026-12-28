
import ctypes
from ctypes import wintypes


user32 = ctypes.WinDLL("user32", use_last_error=True)

GWL_STYLE = -16
GA_ROOT = 2

WS_CHILD = 0x40000000
WS_POPUP = 0x80000000
WS_CAPTION = 0x00C00000
WS_THICKFRAME = 0x00040000
WS_SYSMENU = 0x00080000
WS_MINIMIZEBOX = 0x00020000
WS_MAXIMIZEBOX = 0x00010000

SWP_NOACTIVATE = 0x0010
SWP_SHOWWINDOW = 0x0040
SWP_FRAMECHANGED = 0x0020

HWND_TOP = 0


user32.GetAncestor.argtypes = [
    wintypes.HWND,
    wintypes.UINT
]
user32.GetAncestor.restype = wintypes.HWND

user32.FindWindowW.argtypes = [
    wintypes.LPCWSTR,
    wintypes.LPCWSTR
]
user32.FindWindowW.restype = wintypes.HWND

user32.FindWindowExW.argtypes = [
    wintypes.HWND,
    wintypes.HWND,
    wintypes.LPCWSTR,
    wintypes.LPCWSTR
]
user32.FindWindowExW.restype = wintypes.HWND

user32.SetParent.argtypes = [
    wintypes.HWND,
    wintypes.HWND
]
user32.SetParent.restype = wintypes.HWND

user32.GetWindowLongW.argtypes = [
    wintypes.HWND,
    ctypes.c_int
]
user32.GetWindowLongW.restype = ctypes.c_long

user32.SetWindowLongW.argtypes = [
    wintypes.HWND,
    ctypes.c_int,
    ctypes.c_long
]
user32.SetWindowLongW.restype = ctypes.c_long

user32.SetWindowPos.argtypes = [
    wintypes.HWND,
    wintypes.HWND,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_int,
    ctypes.c_int,
    wintypes.UINT
]
user32.SetWindowPos.restype = wintypes.BOOL


def attach_to_desktop(root):
    root.update_idletasks()

    hwnd = user32.GetAncestor(
        root.winfo_id(),
        GA_ROOT
    )

    progman = user32.FindWindowW(
        "Progman",
        None
    )

    if not hwnd:
        raise RuntimeError("Could not find application window.")

    if not progman:
        raise RuntimeError("Could not find Windows desktop.")

    desktop_width = user32.GetSystemMetrics(0)
    desktop_height = user32.GetSystemMetrics(1)

    style = user32.GetWindowLongW(
        hwnd,
        GWL_STYLE
    )

    style &= ~(
        WS_POPUP
        | WS_CAPTION
        | WS_THICKFRAME
        | WS_SYSMENU
        | WS_MINIMIZEBOX
        | WS_MAXIMIZEBOX
    )

    style |= WS_CHILD

    user32.SetWindowLongW(
        hwnd,
        GWL_STYLE,
        style
    )

    user32.SetParent(
        hwnd,
        progman
    )

    result = user32.SetWindowPos(
        hwnd,
        HWND_TOP,
        0,
        0,
        desktop_width,
        desktop_height,
        SWP_NOACTIVATE
        | SWP_SHOWWINDOW
        | SWP_FRAMECHANGED
    )

    if not result:
        raise ctypes.WinError(ctypes.get_last_error())

    print("\nTEMPORARY FOREGROUND DESKTOP TEST")
    print("Application HWND:", hex(hwnd))
    print("Desktop HWND:", hex(progman))
    print("Desktop dimensions:", desktop_width, "x", desktop_height)
    print("Window positioned above desktop icons.")
