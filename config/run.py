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
# Entry point
from config import init_data as idt
from config import la
import sys
import shlex
def start_cli():
    ec = la.main()
    return ec


def main():
    try:
        idt.init_data()
        from config import la

        raw_input = shlex.join(sys.argv[1:]).strip()
        if not raw_input:
            ec = start_cli()
            return ec
        ec = la.parser.parse(raw_input, is_cli=False)
        return ec
    except KeyboardInterrupt:
        return 130
    except Exception as e:
        print(f"{e}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())