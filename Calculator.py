class Calculator:
    def __init__(self) -> None:
        # Initialize memory to 0
        self.memory: float = 0

    def add(self, a: float, b: float) -> float:
        """Add two numbers."""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Subtract b from a."""
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """Multiply two numbers."""
        return a * b

    def divide(self, a: float, b: float) -> float:
        """Divide a by b."""
        if b != 0:
            return a / b
        else:
            raise ValueError("Cannot divideby zero.")

    def nth_root(self, base: float, n: float) -> float:
        """Calculate the nth root of a number."""
        if base >= 0:
            return base ** (1 / n)
        else:
            raise ValueError("Base must be non-egative.")

    def reset_memory(self) -> None:
        """Reset the memory value to 0."""
        self.memory = 0

