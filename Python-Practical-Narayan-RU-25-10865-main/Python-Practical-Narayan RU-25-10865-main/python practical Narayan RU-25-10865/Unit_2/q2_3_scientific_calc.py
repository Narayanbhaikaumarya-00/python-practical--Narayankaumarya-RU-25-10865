# Name: Piyush Kumar | Roll No: RU-25-10964 | Unit: 2 | Question: 2.3
import math

class NegativeSqrtError(Exception):
    pass

history = []

def calculate(choice):
    if choice in ("1", "2", "3", "4", "5"):
        a = float(input("First number: "))
        b = float(input("Second number: "))
        if choice == "1": return f"{a} + {b}", a + b
        if choice == "2": return f"{a} - {b}", a - b
        if choice == "3": return f"{a} * {b}", a * b
        if choice == "4": return f"{a} / {b}", a / b
        if choice == "5": return f"{a} ^ {b}", math.pow(a, b)
    elif choice == "6":
        a = float(input("Number: "))
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of negative number")
        return f"sqrt({a})", math.sqrt(a)
    elif choice == "7":
        a = float(input("Number: "))
        return f"log10({a})", math.log10(a)
    elif choice == "8":
        deg = float(input("Angle (degrees): "))
        return f"sin({deg})", math.sin(math.radians(deg))
    raise ValueError("Invalid option")

while True:
    print("\n1.+ 2.- 3.* 4./ 5.pow 6.sqrt 7.log10 8.sin 9.History 0.Exit")
    ch = input("Choice: ")
    if ch == "0":
        break
    if ch == "9":
        for item in history:
            print(item)
        continue
    try:
        expr, res = calculate(ch)
    except (ValueError, ZeroDivisionError, OverflowError, NegativeSqrtError) as e:
        print("Error:", e)
    else:
        entry = f"{expr} = {res:.4f}"
        history.append(entry)
        print("Result:", entry)
    finally:
        print("Audit: operation attempt finished.")
