from lexer import tokenize
from parser import parse
from semantic import semantic_check
from tac import generate_tac


with open("contoh_input.txt") as f:
    source = f.read()

print("===== SOURCE CODE =====")
print(source)

tokens = tokenize(source)

print("\n===== LEXICAL ANALYSIS =====")

for token in tokens:
    print(token)

ast = parse(tokens)

ast.show()

semantic_check(ast)

generate_tac(ast)