import sys
import os
sys.path.insert(0, r'd:\L2\PYTHON\programme')

files_to_check = [
    'core.yt_downloader',
    'core.download_worker', 
    'core.downloader',
    'core.app_controller',
    'core.categorizer',
    'core.file_utils',
    'core.path_manager',
    'database.db_manager',
    'ui.main_window',
    'ui.downloads_table',
    'ui.tool_bar',
    'ui.menu_bar',
    'ui.progress_dialog',
    'ui.manual_dialog',
    'dowload.download_manager',
    'dowload.add_url',
]

errors = []
for module_name in files_to_check:
    try:
        __import__(module_name)
        print("[OK] " + module_name)
    except ModuleNotFoundError as e:
        print("[MISS] " + module_name + ": " + str(e))
        errors.append((module_name, str(e)))
    except Exception as e:
        print("[ERROR] " + module_name + ": " + type(e).__name__ + ": " + str(e))
        errors.append((module_name, str(e)))

if errors:
    print("\n" + str(len(errors)) + " modules with issues")
else:
    print("\nAll modules import successfully!")
