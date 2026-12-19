from config import variables as v
import shutil

def init_data():
    created = False
    dirs = [v.DATA_DIR, v.XDG_DIR]
    xdg_files = [v.PATH_LCMD, v.LOG_FILE_PATH, v.PATH_EDITOR]

    for dir in dirs:
        if not dir.exists():
            dir.mkdir(parents=True, exist_ok=True)
            created = True
    if not v.DATA_PATH.exists():
        shutil.copy(v.PD, v.DATA_PATH)
        created = True
    for file in xdg_files:
        if not file.exists():
            file.touch(exist_ok=True)
            created = True

    return created