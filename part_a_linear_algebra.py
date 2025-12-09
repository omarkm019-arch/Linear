import numpy as np
from sympy import Matrix, pprint, Rational

def clean_matrix(M):
    M2 = []
    for row in M.tolist():
        clean_row = []
        for val in row:
            try:
                if float(val).is_integer():
                    clean_row.append(int(val))
                else:
                    clean_row.append(Rational(val).limit_denominator())
            except:
                clean_row.append(val)
        M2.append(clean_row)
    return Matrix(M2)

def read_matrix():
    print("\nCommands: back | restart | skip | exit\n")
    while True:
        raw = input("Enter number of rows: ").strip().lower()
        if raw == "exit":
            return None
        try:
            rows = int(raw)
            break
        except:
            print("Invalid input.\n")

    while True:
        raw = input("Enter number of columns: ").strip().lower()
        if raw == "exit":
            return None
        try:
            cols = int(raw)
            break
        except:
            print("Invalid input.\n")

    data = []
    r = 0
    while r < rows:
        raw = input(f"Row {r+1} ({cols} values): ").strip().lower()
        if raw == "exit":
            return None
        if raw == "restart":
            data = []
            r = 0
            print("Matrix restarted.\n")
            continue
        if raw == "back":
            if r > 0:
                r -= 1
                data.pop()
                print("Returned.\n")
            else:
                print("Already at first row.\n")
            continue
        if raw == "skip":
            data.append([0]*cols)
            r += 1
            continue
        parts = raw.split()
        if len(parts) != cols:
            print("Incorrect number of values.\n")
            continue
        try:
            row = [float(x) for x in parts]
        except:
            print("Invalid number.\n")
            continue
        data.append(row)
        r += 1

    return np.array(data, dtype=float)

def ref(A):
    return clean_matrix(Matrix(A).echelon_form())

def rref_matrix(A):
    return clean_matrix(Matrix(A).rref()[0])

def add(A, B):
    return clean_matrix(Matrix(A + B))

def subtract(A, B):
    return clean_matrix(Matrix(A - B))

def scalar_multiply(A, k):
    return clean_matrix(Matrix(A * k))

def multiply(A, B):
    return clean_matrix(Matrix(A @ B))

def determinant(A):
    return Matrix(A).det()

def cramers_rule():
    raw = input("Enter system size n: ").strip().lower()
    if raw == "exit":
        return
    n = int(raw)

    print("\nMatrix A:")
    A_vals = read_matrix()
    if A_vals is None:
        return
    A = Matrix(A_vals)

    b_vals = []
    for i in range(n):
        raw = input(f"b{i+1}: ").strip().lower()
        if raw == "exit":
            return
        b_vals.append(float(raw))
    b = Matrix(b_vals)

    detA = A.det()
    if detA == 0:
        print("det(A)=0 → No unique solution.")
        return

    sol = []
    for i in range(n):
        Ai = A.copy()
        Ai[:, i] = b
        sol.append(Ai.det() / detA)

    pprint(sol)

def linear_independence():
    A_vals = read_matrix()
    if A_vals is None:
        return
    A = Matrix(A_vals)
    rank = A.rank()
    print("Rank:", rank)
    print("Independent" if rank == A.shape[1] else "Dependent")

def basis_and_spaces():
    A_vals = read_matrix()
    if A_vals is None:
        return
    A = Matrix(A_vals)
    print("\nRow Space Basis:")
    pprint(A.rowspace())
    print("\nColumn Space Basis:")
    pprint(A.columnspace())
    print("\nRank =", A.rank())

def eigen():
    A_vals = read_matrix()
    if A_vals is None:
        return
    A = Matrix(A_vals)
    print("\nEigenvalues:")
    pprint(A.eigenvals())
    print("\nEigenvectors:")
    pprint(A.eigenvects())

def diagonalization():
    A_vals = read_matrix()
    if A_vals is None:
        return
    A = Matrix(A_vals)
    try:
        P, D = A.diagonalize()
        print("\nP:"); pprint(clean_matrix(P))
        print("\nD:"); pprint(clean_matrix(D))
    except:
        print("Not diagonalizable.")

def linear_algebra_menu():
    while True:
        print("\n===== Part A Menu =====")
        print("1. REF")
        print("2. RREF")
        print("3. Matrix Operations")
        print("4. Determinant")
        print("5. Cramer's Rule")
        print("6. Linear Independence")
        print("7. Basis / Spaces")
        print("8. Eigenvalues / Eigenvectors")
        print("9. Diagonalization")
        print("10. Back")

        c = input("Choose: ").strip().lower()
        if c == "exit":
            return

        if c == "1":
            A = read_matrix()
            if A is not None:
                pprint(ref(A))

        elif c == "2":
            A = read_matrix()
            if A is not None:
                pprint(rref_matrix(A))

        elif c == "3":
            print("\n1.Add  2.Sub  3.Scalar  4.Multiply")
            op = input("Choose: ").strip().lower()
            if op == "exit":
                continue

            A = read_matrix()
            if A is None:
                continue

            if op in ["1", "2", "4"]:
                print("\nMatrix B:")
                B = read_matrix()
                if B is None:
                    continue

            if op == "1":
                pprint(add(A, B))
            elif op == "2":
                pprint(subtract(A, B))
            elif op == "3":
                raw = input("k: ").strip().lower()
                if raw == "exit":
                    continue
                k = float(raw)
                pprint(scalar_multiply(A, k))
            elif op == "4":
                pprint(multiply(A, B))

        elif c == "4":
            A = read_matrix()
            if A is None:
                continue
            if A.shape[0] != A.shape[1]:
                print("Determinant requires square matrix.")
                continue
            print("det(A) =", determinant(A))

        elif c == "5":
            cramers_rule()

        elif c == "6":
            linear_independence()

        elif c == "7":
            basis_and_spaces()

        elif c == "8":
            eigen()

        elif c == "9":
            diagonalization()

        elif c == "10":
            break
