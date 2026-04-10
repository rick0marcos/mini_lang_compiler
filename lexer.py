import re

TOKEN_SPEC = [
    ('NUMBER', r'\d+'),
    ('IDENT', r'[a-zA-Z_]\w*'),
    ('PLUS', r'\+'),
    ('EQUAL', r'='),
    ('NEWLINE', r'\n'),
    ('SKIP', r'[ \t]+'),
]

def tokenize(code):
    tokens = []
    regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in TOKEN_SPEC)

    for match in re.finditer(regex, code):
        kind = match.lastgroup
        value = match.group()

        if kind == 'NUMBER':
            tokens.append(('NUMBER', int(value)))
        elif kind == 'IDENT':
            tokens.append(('IDENT', value))
        elif kind in ('PLUS', 'EQUAL', 'NEWLINE'):
            tokens.append((kind, value))

    return tokens