class Calculator:
    def __init__(self) -> None:
        # Initialize memory to 0
        self.memory: float = 0

    def add(self, a: float) -> float:
        """Add a number to the memory."""
        self.memory += a
        return self.memory

    def subtract(self, a: float) -> float:
        """Subtract a number from the memory."""
        self.memory -= a
        return self.memory

    def multiply(self, a: float) -> float:
        """Multiply the memory by a number."""
        self.memory *= a
        return self.memory

    def divide(self, a: float) -> float:
        """Divide the memory by a number."""
        if a != 0:
            self.memory /= a
            return self.memory
        else:
            raise ValueError("Cannot divide by zero.")

    def nth_root(self, n: float) -> float:
        """Calculate the nth root of the memory."""
        if self.memory >= 0:
            self.memory = self.memory ** (1 / n)
            return self.memory
        else:
            raise ValueError("Memory must be non-negative.")

    def reset_memory(self) -> None:
        """Reset the memory value to 0."""
        self.memory = 0
