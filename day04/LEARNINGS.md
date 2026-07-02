# Day 4 Summary – Python Operators, Type Conversion & Error Handling

## Topics Covered

### 1. Arithmetic Operators
Learned how Python performs mathematical operations using:
- `+` Addition
- `-` Subtraction
- `*` Multiplication
- `/` Division (returns a float)
- `//` Floor Division (returns the quotient rounded down)
- `%` Modulus (returns the remainder)
- `**` Exponentiation (raises a number to a power)

**Key Learning:** Understood the differences between `/` and `//`, practical uses of `%`, and the use of `**` for exponentiation.

---

### 2. Comparison (Relational) Operators
Studied how comparison operators evaluate relationships between values and always return a Boolean result (`True` or `False`).

Operators covered:
- `==`
- `!=`
- `>`
- `<`
- `>=`
- `<=`

**Applications:**
- Login verification
- Age validation
- Student grading
- Decision making

---

### 3. Logical Operators
Learned how to combine multiple conditions using:
- `and`
- `or`
- `not`

Covered:
- Truth tables
- Short-circuit evaluation
- Combining multiple conditions in real-world programs

---

### 4. Type Conversion
Learned explicit type conversion using:
- `int()`
- `float()`
- `str()`
- `bool()`

**Key Learning:**
- `input()` always returns a string.
- Data must often be converted before performing calculations or comparisons.

---

### 5. Operator Precedence
Learned Python's order of evaluating expressions:

1. Parentheses `()`
2. Exponentiation `**`
3. Multiplication, Division, Floor Division, Modulus
4. Addition and Subtraction
5. Comparison Operators
6. `not`
7. `and`
8. `or`

**Key Learning:**
- Parentheses improve readability and remove ambiguity.

---

### 6. Common Type Conversion Errors
Studied common exceptions caused by invalid conversions.

Examples:
- `int("Hello")`
- `int("25.5")`

Learned to handle invalid input using `try-except`.

---

### 7. Python Best Practices
Researched industry-recommended coding practices.

Key takeaways:
- Prefer explicit type conversion.
- Validate user input before processing.
- Catch specific exceptions (`ValueError`, `TypeError`) instead of using generic `except`.
- Keep `try` blocks focused.
- Write readable and maintainable code.
- Use parentheses for complex expressions.
- Understand truthy and falsy values.

---

## Practical Tasks Completed

### Task 1 – Login Validation System
Built a login system that:
- Validates username length.
- Validates password length.
- Validates user age.
- Uses logical operators (`and`, `or`, `not`).
- Implements `try-except` for input validation.
- Provides specific error messages.
- Uses loops to repeatedly prompt the user until valid input is entered.

---

### Task 2 – Multi-Operation Calculator
Developed a calculator that:
- Accepts two numeric inputs.
- Performs:
  - Addition
  - Subtraction
  - Multiplication
  - Division
  - Modulus
  - Exponentiation
- Uses explicit type conversion.
- Handles invalid operator selection.
- Handles division by zero.
- Formats output clearly.
- Uses loops to perform multiple operations on the same inputs.

---

## Research Conducted
Compared learning from:
- ChatGPT
- Gemini
- Claude
- Python Best Practices article on Type Conversion

Key insights:
- Explicit type conversion improves code readability and reliability.
- Operator precedence prevents logical errors.
- Parentheses improve code clarity.
- Professional error handling uses specific exceptions and focused `try` blocks.
- Clean, maintainable code is preferred over clever but complex solutions.

---

## Skills Gained
- Arithmetic operations
- Conditional logic
- Logical reasoning in programs
- Type conversion
- Exception handling
- Operator precedence
- Input validation
- Loop-based program flow
- Writing cleaner and more maintainable Python code