from pathlib import Path
import os
import ctypes




def downloads_folder() -> Path:
    """
    Return the current user's Downloads folder on Windows.
    Always returns a Path – if the shell call fails, it falls back
    to %USERPROFILE%\Downloads.
    """
    # GUID for the Downloads folder
    FOLDERID_Downloads = ctypes.c_char_p(
        b'{374DE290-123F-4565-9164-39C4925E467B}'
    )

    try:
        shell32 = ctypes.windll.shell32
        ole32  = ctypes.windll.ole32

        path_ptr = ctypes.c_wchar_p()
        ole32.CoInitialize(None)

        # 0 == S_OK
        result = shell32.SHGetKnownFolderPath(
            ctypes.byref(FOLDERID_Downloads), 0, 0, ctypes.byref(path_ptr)
        )
        if result == 0 and path_ptr:
            return Path(path_ptr.value)
    except Exception:
        # Any problem (missing DLL, COM init failure, etc.) falls through
        pass
    finally:
        # Clean up COM if it was initialized
        try:
            ole32.CoUninitialize()
        except Exception:
            pass

    # ----- Fallback -------------------------------------------------
    # %USERPROFILE% is always defined for a logged‑in Windows user
    user_profile = os.getenv("USERPROFILE")
    if user_profile:
        return Path(user_profile) / "Downloads"

    # As a last resort, use the home directory from pathlib
    return Path.home() / "Downloads"


# ------------------- Use the function -------------------
download_dir = downloads_folder()          # always a Path, never None
output_file = download_dir / "results.txt"

# Ensure the folder exists (normally it does)
download_dir.mkdir(parents=True, exist_ok=True)

output_file.write_text("Your results go here.\n", encoding="utf-8")
print(f"Saved to {output_file}")

