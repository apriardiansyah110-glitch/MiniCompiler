def generate_tac(ast):

    print("\n===== THREE ADDRESS CODE =====")

    print(f"t1 = {ast.condition}")

    print("ifFalse t1 goto L1")

    print(ast.true_stmt)

    print("goto L2")

    print("L1:")

    print(ast.false_stmt)

    print("L2:")