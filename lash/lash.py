import shlex
import json
from config import variables as v
import sys
class Parser:
    def __init__(self):
        pass
    def parse(self, log: str):
        lexer = shlex.shlex(log,
                            punctuation_chars=True, posix=True)
        lexer.whitespace_split = True
        tokens = list(lexer)
        i=0
        try:
            while i<len(tokens):
                token = tokens[i]
        except Exception as e:
            print(f"{e}")
    # Function to parse redirecting
    def parse_redirecting(self, log: str):
        # Tokenize string
        try:
            with open(v.DATA_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
            shell = data["shell"]
            if shell is not None:
                tokens = shlex.shlex(log, posix=True, punctuation_chars=True)
                tokens.whitespace_split = True
                tokens = list(tokens)
                redirects = []
                command_tokens = []
                i = 0
                OPERATORS = ("<", "<<", "<<<", ">", ">>")
                while i < len(tokens):
                    token = tokens[i]
                    if token in OPERATORS:
                        if tokens[i+1] in OPERATORS:
                            raise SyntaxError(f"syntax error near unexpected token `{tokens[i+1]}'")

                        if i+1 < len(tokens):
                            if command_tokens and command_tokens[-1].isdigit():
                                fd = command_tokens.pop()
                            else:
                                fd = "0" if token.startswith("<") else "1"
                            target = tokens[i+1]
                            redirects.append({
                                "operator": token,
                                "fd": fd,
                                "target": target
                            })
                            i+=2
                            continue
                    else:
                        raise SyntaxError("syntax error near unexpected token `newline'")
                    redirects.append([token])
                    i+=1
                return redirects
            print("""Shell is not selected. Select a shell before running shell commands \
            with 'shell --select' or shell shell_name""", file=sys.stderr)
            return None

        except ValueError as e:
            print(f"{e}", file=sys.stderr)
        except Exception as e:
            print(f"{e}", file=sys.stderr)
        return None
    def redirecting_shell(self, log: str):
        redirects = self.parse_redirecting(log)