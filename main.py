from part_a_linear_algebra import linear_algebra_menu
from part_b_differential_equations import differential_menu

def main():
    while True:
        print("\n==============================")
        print("        ME2 — Main Menu")
        print("==============================")
        print("1. Part A — Linear Algebra")
        print("2. Part B — Differential Equations")
        print("3. Exit")
        choice = input("Choose: ")

        if choice == "1":
            linear_algebra_menu()
        elif choice == "2":
            differential_menu()
        elif choice == "3":
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
