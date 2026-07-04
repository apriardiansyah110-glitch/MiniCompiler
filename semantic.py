declared = ['x', 'y']

def semantic_check(ast):

    print("\n===== SEMANTIC ANALYSIS =====")

    condition_var = ast.condition.split()[0]

    if condition_var in declared:
        print(f"Variabel {condition_var} valid")
    else:
        print(f"ERROR : Variabel {condition_var} belum dideklarasikan")

    print("Tidak ditemukan kesalahan lain.")