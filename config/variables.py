# Copyright (C) 2026 SIBDuck
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

"""The module that contains variables"""

import os
import pathlib
from importlib.resources import files, as_file
# Names
DAEMON_NAME = "lad"
UTILITY_NAME = "la"
DR_NAME = "linux-achievements"
APP_NAME = "Linux Achievements"
running = True
CURRENT_SHELL = None
record = True
min_len = None
ec = None
# Paths
## Shells
BASH_BINARY_PATH = pathlib.Path("/usr/bin/bash")
ZSH_BINARY_PATH = pathlib.Path("/usr/bin/zsh")
FISH_BINARY_PATH = pathlib.Path("/usr/bin/fish")
USRBIN_PATH = pathlib.Path("/usr/bin")

HOME_DIR = pathlib.Path.home()

DATA_DIR = HOME_DIR / ".local" / "share" / DR_NAME
XDG_DIR = pathlib.Path(os.getenv("XDG_RUNTIME_DIR") or f"/run/user/{os.getuid()}") / DR_NAME

LASH_HISTORY_SHELL = HOME_DIR / ".lash_history_shell"
LASH_HISTORY_CLI = HOME_DIR / ".lash_history_cli"
GOTO_DIR = None # pathlib.Path()
PATH_LCMD = XDG_DIR / "last_cmd"
PATH_EDITOR = XDG_DIR / "editor"
PATH_DISABLED = XDG_DIR / "disabled"

with as_file(files("assets").joinpath("achievements.json")) as f:
    ACHIEVEMENTS_PATH = f

with as_file(files("assets").joinpath("images/tux.png")) as f:
    APP_ICON = f

with as_file(files("assets").joinpath("player_data.json")) as f:
    PD = f

with as_file(files("assets").joinpath("scripts")) as p:
    SCRIPTS_DIR = p


with as_file(files("assets").joinpath("scripts/bash_hook.sh")) as f:
    BASH_HOOK_PATH = f

with as_file(files("assets").joinpath("scripts/zsh_hook.sh")) as f:
    ZSH_HOOK_PATH = f

with as_file(files("assets").joinpath("scripts/hook.fish")) as f:
    FISH_HOOK_PATH = f

with as_file(files("assets").joinpath("services/lad.service")) as f:
    LAD_SERVICE = f

with as_file(files("assets").joinpath("services/lad.RUN")) as f:
    LAD_RUN = f

BASH_HOOK = HOME_DIR / pathlib.Path(f".local/share/{DR_NAME}") / BASH_HOOK_PATH.resolve().name
ZSH_HOOK = HOME_DIR / pathlib.Path(f".local/share/{DR_NAME}") / ZSH_HOOK_PATH.resolve().name
FISH_HOOK = HOME_DIR / pathlib.Path(f".local/share/{DR_NAME}") / FISH_HOOK_PATH.resolve().name


IMAGES_DIR = APP_ICON.parent
ASSETS_DIR = ACHIEVEMENTS_PATH.parent
DATA_PATH = DATA_DIR / "player_data.json"
DAEMON_BIN_PATH = USRBIN_PATH / DAEMON_NAME
LOG_FILE_PATH = XDG_DIR / 'daemon.log'

cmd = ''
parsed = []
# State variables
vim_time_s = 0
vim_time_ = 0
vim_tm1 = 0
vim_tm2 = 0
editor = None
last_trigger = None
vim_time_flag = False
vim_close_flag = False
open_vi_flag = False
rm_rf_flag = False
poweroff_reboot_flag = False
ls_a_flag = False
shrc_flag = False
repeater_flag = False
nano_close_flag = False
nano_open_flag = False
vim_nano_exst_flag = False
t1 = 0
repeater_times = 0
# Patterns
BASH_PATTERN = r"^:\s*(.*?)\s*$"
RECURSION_PATTERN = r"^\s*:\s*la(?:\s+:\s*la)*\s*$"
PIPE_PATTERN = r"^(?!:!)([^|]+)\|(.*)"
vim_find_re = r"^\s*(?:(?:sudo|su|env|time|nice|setsid|nohup|stdbuf)\s+(?:-[^\s]+\s+)*)*(vim|vi|micro|nvim|view|vimdiff)(?:\s+|$)"
vi_find_re = r"^\s*(?:(?:sudo|su|env|time|nice|setsid|nohup|stdbuf)\s+(?:-[^\s]+\s+)*)*(vi)(?:\s+|$)"
ls_a_find_re = r"^\s*(?:(?:sudo|su|env|time|nice|setsid|nohup|stdbuf)\s+(?:-[^\s]+\s+)*)*ls\s+-(?:[^\s]*a[^\s]*)(?:\s+|$)"
poweroff_find_re = r"^\s*(?:(?:sudo|su|env|time|nice|setsid|nohup|stdbuf)\s+(?:-[^\s]+\s+)*)*poweroff\s*$"
reboot_find_re = r"^\s*(?:(?:sudo|su|env|time|nice|setsid|nohup|stdbuf)\s+(?:-[^\s]+\s+)*)*reboot\s*$"
shrc_find_re = r"^\s*(?:(?:sudo|su|env|time|nice|setsid|nohup|stdbuf)\s+(?:-[^\s]+\s+)*)*(?:vi|vim|nvim|micro|emacs|nano)\s+(?:~?\/)?\.[^\s]*shrc\s*$"
rm_rf_find_re = r"^\s*rm\s+-(?:[^\s]*r[^\s]*f|[^\s]*f[^\s]*r|[^\s]*r\s+-[^\s]*f|[^\s]*f\s+-[^\s]*r)\s+\/\s*$"
nano_find_re = r"^\s*(?:(?:sudo|su|env|time|nice|setsid|nohup|stdbuf)\s+(?:-[^\s]+\s+)*)*(nano)(?:\s+|$)"
vim_nano_exst_find_re = r"""^\s*(?:(?:sudo|su|env|time|nice|setsid|nohup|stdbuf)\s+(?:-[^\s]+\s+)*)*(?:vi|vim|nvim|micro|emacs|nano)\s+(?:-[^\s]+\s+)*(?:"([^"\\n]+)"|'([^'\\n]+)'|((?:[^\s\\n]|\\ )+))\s*$"""
last_cmd_find_re = r"^\s*!!\s*$"
