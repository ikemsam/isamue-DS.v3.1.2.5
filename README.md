# Calculator Module

This README file introduces the `Calculator.py` module, offering a versatile calculator class with essential arithmetic operations, memory functionality , and nth root calculation capabilities.

## Installation and Usage

There are two primary ways to utilize the `Calculator` module:

**1. Local Installation :**

   If you intend to employ the `Calculator` module within a specific project, follow these steps to install it locally:
 - **Clone the Repository:**

      ```bash
      git clone https://github.com/TuringCollegeSubmissions/isamue-DS.v3.1.2.5
      cd calculator
      ```

 - **Install the Modules:**

      ```bash
      pip install 
      ```

**2. Usage :**

   1. Begin by importing the Calculator class from the module:

   ```python
   from Calculator import Calculator
   ```
   2. To start performing calculations, create an instance of the Calculator class:
   ```python
   calculator = Calculator()
   ```
   3. The Calculator class allows you to calculate the nth root of a number:
   ```python
   result = calculator.nth_root(3)  # Returns approximately 2.0 (Should 8 be added)
   ```
   4. The Calculator class supports the following fundamental arithmetic operations:
 - **Addition:**

   ```python
   result = calculator.add(3)  # Returns 3
   ```

 - **Subtraction:**

   ```python
   result = calculator.subtract(4)  # Returns (-1 should 3 be added)
   ```

 - **Multiplication:**

   ```python
   result = calculator.multiply(2)  # Returns 6 should 3 be added
   ```

 - **Division:**

   ```python
   result = calculator.divide(2)  # Returns 5 should 10 be added
   ```

   4. The Calculator class allows you to calculate the nth root of a number:
   ```python
   result = calculator.nth_root(3)  # Returns approximately 2.0 (cube root of 8 ,assuming 8 was added)
   ```
  5. The calculator includes memory functionality:

- **Memory Value:** The calculator maintains a memory value that starts at 0.
- **Using Memory:** When performing arithmetic operations, the calculator uses the value stored in memory.
  -  For example:
      - If the first operation performed is calculator.add(2), the result is 2.
      - If calculator.add(2) is performed again, the result is 4 (using the value stored in memory).
      - At this point, the value stored in memory is 4.
- **Reset Memory:** To reset the memory value to 0, use
   ```python
   calculator.reset_memory()
   ```
## Unit Tests
To ensure the correctness of the Calculator class, we’ve written unit tests. These tests cover various scenarios and verify that the methods behave as expected.
Run the tests using the following command:
   ```python
   python -m unittest discover
   ```


