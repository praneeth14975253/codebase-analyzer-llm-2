import re

def closing_brace(code, start):
    depth = 0
    for i in range(start, len(code)):
        if code[i] == "{":
            depth += 1
        elif code[i] == "}":
            depth -= 1
            if depth == 0:
                return i
    return len(code)-1

def calculate_complexity(body):
    patterns = [
        r"\bif\s*\(",
        r"\bfor\s*\(",
        r"\bwhile\s*\(",
        r"\bcase\b",
        r"&&",
        r"\|\|"
    ]
    return 1 + sum(len(re.findall(p, body)) for p in patterns)

def extract_methods(code):
    pattern = re.compile(
        r"(public|protected|private)?\s*"
        r"(static\s+)?"
        r"([\w<>\[\],.?]+)\s+"
        r"(\w+)\s*"
        r"\(([^()]*)\)\s*"
        r"(?:throws\s+[^\{]+)?\{"
    )

    methods = []

    for match in pattern.finditer(code):
        opening = code.find("{", match.start())
        closing = closing_brace(code, opening)
        body = code[opening:closing+1]

        methods.append({
            "name": match.group(4),
            "signature":
                f"{match.group(3)} {match.group(4)}({match.group(5).strip()})",
            "start_line": code.count("\n",0,match.start())+1,
            "end_line": code.count("\n",0,closing)+1,
            "complexity": calculate_complexity(body),
            "description": ""
        })

    return methods
