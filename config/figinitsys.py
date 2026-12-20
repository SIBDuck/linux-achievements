import psutil
def detect_sys():
    try:
        pid1 = psutil.Process(1).name()
        if "systemd" in pid1:
            return "systemd"
        if "runit" in pid1:
            return "runit"
    except psutil.Error:
        pass
    return "unknown"