import math


class NegativeSqrtError(ValueError):
    """Raised when square root is requested for a negative number."""


class ScientificCalculator:
    def __init__(self) -> None:
        self.history: list[str] = []

    def compute(self, op: str, a: float, b: float | None = None) -> float | None:
        try:
            if op == "div":
                result = a / b  # type: ignore[operator]
            elif op == "pow":
                result = math.pow(a, b)  # type: ignore[arg-type]
            elif op == "sqrt":
                if a < 0:
                    raise NegativeSqrtError("Cannot compute square root of a negative number.")
                result = math.sqrt(a)
            elif op == "log":
                result = math.log10(a)
            elif op == "sin":
                result = math.sin(math.radians(a))
            else:
                raise ValueError(f"Unsupported operation: {op}")
        except (ZeroDivisionError, ValueError, OverflowError, NegativeSqrtError) as exc:
            print(f"[ERROR] {op}: {exc}")
            return None
        else:
            record = f"{op}({a}, {b}) = {result:.4f}"
            self.history.append(record)
            return result
        finally:
            print(f"[AUDIT] Executed '{op}' | Valid records: {len(self.history)}")


if __name__ == "__main__":
    calc = ScientificCalculator()
    calc.compute("div", 10, 2)
    calc.compute("div", 10, 0)
    calc.compute("sqrt", -9)
    calc.compute("log", 1000)
    calc.compute("sin", 90)
    print("History:", calc.history)