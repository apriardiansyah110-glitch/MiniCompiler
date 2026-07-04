class AST:

    def __init__(self):
        self.condition = ""
        self.true_stmt = ""
        self.false_stmt = ""

    def show(self):

        print("\n===== ABSTRACT SYNTAX TREE =====")

        print("IF")
        print("├── Condition :", self.condition)
        print("├── True      :", self.true_stmt)
        print("└── False     :", self.false_stmt)


def parse(tokens):

    ast = AST()

    ast.condition = f"{tokens[2][1]} {tokens[3][1]} {tokens[4][1]}"

    ast.true_stmt = f"{tokens[8][1]} = {tokens[10][1]}"

    ast.false_stmt = f"{tokens[16][1]} = {tokens[18][1]}"

    return ast