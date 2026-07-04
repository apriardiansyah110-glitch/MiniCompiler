import re

TOKEN_SPECIFICATION = [
    ('IF', r'if'),
    ('ELSE', r'else'),
    ('NUMBER', r'\d+'),
    ('ID', r'[A-Za-z_][A-Za-z0-9_]*'),
    ('OP', r'[><]'),
    ('ASSIGN', r'='),
    ('LPAREN', r'\('),
    ('RPAREN', r'\)'),
    ('LBRACE', r'\{'),
    ('RBRACE', r'\}'),
    ('SEMICOLON', r';'),
    ('NEWLINE', r'\n'),
    ('SKIP', r'[ \t]+'),
    ('MISMATCH', r'.'),
]

token_regex = '|'.join(
    f'(?P<{name}>{pattern})'
    for name, pattern in TOKEN_SPECIFICATION
)

def tokenize(code):
    tokens = []

    for match in re.finditer(token_regex, code):
        kind = match.lastgroup
        value = match.group()

        if kind in ('SKIP', 'NEWLINE'):
            continue

        if kind == 'MISMATCH':
            raise RuntimeError(f'Karakter tidak dikenal: {value}')

        tokens.append((kind, value))

    return tokens