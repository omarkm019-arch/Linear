from sympy import symbols, Function, Eq, dsolve, sympify, pprint

def read_ode():
    while True:
        raw = input("Enter ODE (or exit): ").strip()
        if raw.lower() == "exit":
            return None
        try:
            expr = sympify(raw)
            if isinstance(expr, Eq):
                return expr
            return Eq(expr, 0)
        except:
            print("Invalid ODE.")

def solve_first_order():
    x = symbols('x')
    y = Function('y')
    ode = read_ode()
    if ode is None:
        return
    try:
        pprint(dsolve(ode))
    except:
        print("Cannot solve.")

def solve_second_order():
    x = symbols('x')
    y = Function('y')
    ode = read_ode()
    if ode is None:
        return
    if "Derivative(y(x), (x, 2))" not in str(ode):
        print("Not second-order ODE.")
        return
    try:
        pprint(dsolve(ode))
    except:
        print("Cannot solve.")

def differential_menu():
    while True:
        print("\n==============================")
        print(" Part B — Differential Equations")
        print("==============================")
        print("1. Solve First-order ODE")
        print("2. Solve Second-order ODE")
        print("3. Back")

        c = input("Choose: ").strip().lower()

        if c == "1":
            solve_first_order()
        elif c == "2":
            solve_second_order()
        elif c == "3" or c == "exit":
            break
        else:
            print("Invalid choice.")
