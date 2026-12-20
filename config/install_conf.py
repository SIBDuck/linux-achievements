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





import shutil
import pathlib
import re
from config import variables as v
import sys
import json
from achievement_manager import manager as mgr
from config import figinitsys as fis
import shlex
import subprocess

class Installer:
    def __init__(self):
        pass

    def install(self, args: list):

        if len(args) == 1:
            return self.interactive_i()

        shell = args[-1]

        if "-f" in args:
            ec1 = self.installation(shell)
            ec0 = self.autostart()
            return 0 if ec0 and ec1 == 0 else 1

        while True:
            try:
                ans = input(f"Are you sure you want to install config for {shell}? [Y/n] > ")
                match ans.lower():
                    case "y" | "yes" | "":
                        ec1 = self.installation(shell)
                        ec0 = self.autost()
                        return 0 if ec0 and ec1 == 0 else 1
                    case "n" | "no":
                        return 0
                    case unknown_status as us:
                        print(f"Unknown action: '{us}'. Try again")
            except KeyboardInterrupt:
                return 130
            except EOFError:
                return 0
            except Exception as e:
                print(f"{e}", file=sys.stderr)
                return 0


    def installation(self, shell):
        try:
            v.DATA_DIR.mkdir(parents=True, exist_ok=True)
            hook, rc_path = "", pathlib.Path("/")
            match shell:
                case "bash" | "zsh":
                    rc_path = pathlib.Path(f"~/.{shell}rc").expanduser()
                    hook = f"""# === Linux Achievements hook
[ -f "$HOME/.local/share/linux-achievements/{shell}_hook.sh" ] && source "$HOME/.local/share/linux-achievements/{shell}_hook.sh"
# ==="""
                    if shell == "bash":
                        shutil.copy2(v.BASH_HOOK_PATH, v.BASH_HOOK)
                    else:
                        shutil.copy2(v.ZSH_HOOK_PATH, v.ZSH_HOOK)

                case "fish":
                    rc_path = pathlib.Path("~/.config/fish/config.fish").expanduser()
                    hook = """# === Linux Achievements hook
test -f "$HOME/.local/share/linux-achievements/hook.fish"; and source "$HOME/.local/share/linux-achievements/hook.fish"
# ==="""
                    shutil.copy2(v.FISH_HOOK_PATH, v.FISH_HOOK)
                case _:
                    print(f"Unknown shell typed: '{shell}'", file=sys.stderr)
                    return 2
            content = rc_path.read_text(encoding='utf-8') if rc_path.exists() else ""
            rc_path.parent.mkdir(parents=True, exist_ok=True)
            if hook not in content:
                with rc_path.open('a', encoding='utf-8') as f:
                    if content and not content.endswith('\n'):
                        f.write('\n')
                    f.write(f'{hook}\n')
            print(f"Successfully installed config for {shell}")
            with open(v.DATA_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
            data["configs_installed"][shell] = True
            mgr.achievement_manager.db.save_data(data)

            return 0
        except Exception as e:
            print(f"{e}", file=sys.stderr)
            return 1

    def uninstall(self, args: list):
        try:
            if len(args) == 1:
                return self.interactive_u()
            rc_path = pathlib.Path("/")
            hook = ""

            shell = args[-1]
            if "-f" not in args:
                while True:
                    ans1 = input(f"Are you sure you want to uninstall {shell} config? [y/n] > ")
                    match ans1.lower():
                        case "y" | "yes":
                            return self.uninstallation(shell)
                        case "n" | "no":
                            return 0
                        case unknown_status as us:
                            print(f"Unknown action: '{us}'. Try again")
            return self.uninstallation(shell)

        except KeyboardInterrupt:
            return 130
        except EOFError:
            return 0
        except Exception as e:
            print(f"{e}", file=sys.stderr)
            return 0
    def uninstallation(self, shell):
        try:
            rc_path = pathlib.Path("/")
            match shell:
                case "bash" | "zsh":
                    rc_path = pathlib.Path(f"~/.{shell}rc").expanduser()
                    if shell == "bash":
                        v.BASH_HOOK.unlink(missing_ok=True)
                    else:
                        v.ZSH_HOOK.unlink(missing_ok=True)
                case "fish":
                    rc_path = pathlib.Path("~/.config/fish/config.fish").expanduser()
                    v.FISH_HOOK.unlink(missing_ok=True)
                case _:
                    print(f"Unknown shell typed: '{shell}'", file=sys.stderr)
                    return 2

            content = rc_path.read_text(encoding='utf-8') if rc_path.exists() else ""
            pattern = r"\n?# === Linux Achievements hook\n.*?\n# ===\n?"
            new_content = re.sub(pattern, "\n", content, flags=re.DOTALL).strip()
            rc_path.write_text(f"{new_content}\n" if new_content else "", encoding="utf-8")

            print(f"Successfully uninstalled config for {shell}")
            with open(v.DATA_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
            data["configs_installed"][shell] = False
            mgr.achievement_manager.db.save_data(data)
            return 0
        except Exception as e:
            print(f"{e}", file=sys.stderr)
            return 1
    def interactive_i(self):
        print("""This script installs the shell script for logging commands""")
        print("""Type 'q' or 'quit' to quit""")
        while True:
            try:
                shell = input("For which shell would you like to install config (bash, zsh, fish, q or quit to quit)? (la CI) > ")
                if shell in ["bash", "zsh", "fish"]:
                    while True:
                        inp = input(f"Are you sure you want to install config for {shell}? [Y/n] (la CI) > ")
                        match inp.lower():
                            case "y" | "yes" | "":
                                return self.installation(shell)
                            case "n" | "no":
                                break
                            case _:
                                print(f"Unknown action. Try again", file=sys.stderr)
                elif shell == "q" or shell == "quit":
                    return 0
                print("Unknown shell typed. Try again", file=sys.stderr)
            except KeyboardInterrupt:
                return 130
            except EOFError:
                return 0
            except Exception as e:
                print(f"{e}", file=sys.stderr)
                return 0

    def interactive_u(self):

        print("""This script uninstalls the shell script for logging commands""")
        print("""Type 'q' or 'quit' to quit""")
        while True:
            try:
                shell = input("For which shell would you like to uninstall config (bash, zsh, fish)? (la CI) > ")
                if shell in ["bash", "zsh", "fish"]:
                    while True:
                        inp = input(f"Are you sure you want to uninstall config for {shell}? [Y/n] (la CI) > ")
                        match inp.lower():
                            case "y" | "yes" | "":
                                return self.uninstallation(shell)
                            case "n" | "no":
                                break
                            case _:
                                print(f"Unknown action. Try again", file=sys.stderr)
                elif shell == "q" or shell == "quit":
                    return 0
                print("Unknown shell typed. Try again", file=sys.stderr)
                return 2
            except KeyboardInterrupt:
                return 130
            except EOFError:
                return 0
            except Exception as e:
                print(f"{e}", file=sys.stderr)
                return 0
    def autost(self):
        while True:
            inp = input("Do you want to autostart daemon? [Y/n] > ")
            match inp.lower():
                case "y" | "yes":
                    return self.autostart()
                case "n" | "no":
                    print("You are able to do it later")
                    return 0
                case _:
                    print("Unknown action. Try again", file=sys.stderr)
    def autostart(self):
        initsys = fis.detect_sys()
        match initsys:
            case "systemd":
                cmd = "systemctl --user enable --now lad.service"
                cmd = shlex.split(cmd)
                res = subprocess.run(cmd)
                return res.returncode

            case "runit":
                src_service = pathlib.Path("/usr/share/linux-achievements/runit/lad")
                if not src_service.exists():
                    print("Runit service template not found in /usr/share/linux-achievements/runit/lad",
                          file=sys.stderr)
                    return 1

                user_sv_dirs = [
                    pathlib.Path("~/.config/service").expanduser(),
                    pathlib.Path("~/.local/service").expanduser(),
                    pathlib.Path("~/.local/share/turnstile/service").expanduser(),
                ]
                target_base = next((d for d in user_sv_dirs if d.is_dir()), None)

                if target_base is None:
                    print(
                        "User runit service directory not found (~/.config/service or ~/.local/service).\n"
                        "Enable user services (e.g. turnstile) or start 'lad' from your WM autostart.",
                        file=sys.stderr,
                    )
                    return 1

                link_path = target_base / "lad"
                if not link_path.exists():
                    link_path.symlink_to(src_service)

                print(f"Runit service linked to {link_path}")
                return 0

            case _:
                return 2

installer = Installer()