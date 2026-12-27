"""Paperdesk in its own window. Windows only; elsewhere use run.sh."""
import ctypes, os, sys, traceback, winreg

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.environ["LOCALAPPDATA"], "Paperdesk")
user32 = ctypes.windll.user32
user32.FindWindowW.restype = ctypes.c_void_p


def tell(text):
    user32.MessageBoxW(None, text, "Paperdesk", 0x40)


def show_open_window():
    window = ctypes.c_void_p(user32.FindWindowW(None, "Paperdesk"))
    if window:
        if user32.IsIconic(window):
            user32.ShowWindow(window, 9)
        user32.SetForegroundWindow(window)


def dark():
    try:
        key = r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize"
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key) as k:
            return winreg.QueryValueEx(k, "AppsUseLightTheme")[0] == 0
    except OSError:
        return False


def main():
    import webview
    import app

    if app.already_running():
        return tell("Paperdesk is already running outside this window, probably from run.bat. "
                    "Close that first, then open Paperdesk again.")
    app.start()
    window = webview.create_window(
        "Paperdesk", f"http://127.0.0.1:{app.PORT}", width=1400, height=860, min_size=(420, 560),
        text_select=True, zoomable=True, background_color="#142421" if dark() else "#dfe8e6")
    app.hosting_changed = lambda on: setattr(window, "confirm_close", on)
    webview.start(private_mode=False, storage_path=os.path.join(DATA, "window"),
                  icon=os.path.join(HERE, "static", "icon.ico"),
                  localization={"global.quitConfirmation":
                                "You're hosting, so closing Paperdesk disconnects everyone. Close it?"})
    app.set_hosting(False)


if __name__ == "__main__":
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    lock = kernel32.CreateMutexW(None, False, "Local\\Paperdesk")
    if ctypes.get_last_error() == 183:  # already open
        show_open_window()
        sys.exit()
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("Paperdesk")
    os.makedirs(DATA, exist_ok=True)
    log = os.path.join(DATA, "paperdesk.log")
    if sys.stderr is None:  # no console when opened from the shortcut
        sys.stdout = sys.stderr = open(log, "w", encoding="utf-8", buffering=1)
    try:
        main()
    except Exception:
        traceback.print_exc()
        tell(f"Paperdesk couldn't start. The details are in {log}")
