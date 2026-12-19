# Name: <Shivam Kumar> | Roll No: <11368> | Unit: 2 | Question: 2.3
# Fault-Tolerant Scientific Calculator & Logger
import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []          # in-memory log of valid calculations
error_count = 0

BINARY = {"add": "+", "sub": "-", "mul": "*", "div": "/", "pow": "^"}
UNARY = ["sqrt", "log", "log10", "sin", "cos", "tan"]


def calculate(op, a, b=None):
    if op == "add": return a + b
    if op == "sub": return a - b
    if op == "mul": return a * b
    if op == "div": return a / b                      # ZeroDivisionError
    if op == "pow": return math.pow(a, b)             # OverflowError / ValueError
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log": return math.log(a)                # ValueError if a <= 0
    if op == "log10": return math.log10(a)
    if op == "sin": return math.sin(math.radians(a))  # degrees
    if op == "cos": return math.cos(math.radians(a))
    if op == "tan": return math.tan(math.radians(a))
    raise ValueError("Unknown operation")


def main():
    global error_count
    print("Operations:", ", ".join(list(BINARY) + UNARY), "| type 'quit' to exit")
    while True:
        op = input("\nOperation: ").strip().lower()
        if op == "quit":
            break
        try:
            if op not in BINARY and op not in UNARY:
                raise ValueError("Unknown operation")
            a = float(input("First number: "))
            b = float(input("Second number: ")) if op in BINARY else None
            result = calculate(op, a, b)
        except ZeroDivisionError:
            error_count += 1
            print("  Error: division by zero.")
        except NegativeSqrtError as e:
            error_count += 1
            print("  Error:", e)
        except OverflowError:
            error_count += 1
            print("  Error: result too large.")
        except ValueError as e:
            error_count += 1
            print("  Error: invalid input/domain ->", e)
        else:
            history.append({"op": op, "a": a, "b": b, "result": result})
            print(f"  Result = {result}")
        finally:
            print(f"  [Audit] valid calculations: {len(history)} | errors: {error_count}")

    print("\n--- Calculation History ---")
    for i, h in enumerate(history, 1):
        print(f"{i}. {h['op']}({h['a']}{'' if h['b'] is None else ', ' + str(h['b'])}) = {h['result']}")


if __name__ == "__main__":
    main()
