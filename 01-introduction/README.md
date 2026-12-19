# Lesson 01 — Introduction to Unit Testing

**Level:** Beginner

**Objective:** Understand the purpose of unit testing and learn how to write simple tests in Python.

## 1. What Is Software Testing?

**Software Testing** is the process of checking whether a program behaves as expected.

Consider a simple function:

```python
def add(a: int, b: int) -> int:
    return a + b
```

How can we make sure it works correctly? We can call it manually:

```python
print(add(2, 3))
print(add(5, 10))
print(add(-2, 2))
```

Output:

```text
5
15
0
```

We inspect the output ourselves and decide whether the function works correctly. This is an example of **manual testing**.

However, imagine a backend application with 500 functions. Checking every function manually after each code change would be inconvenient and time-consuming.

That is why automated testing exists.

## 2. What Is Unit Testing?

**Unit Testing** is a type of automated software testing that verifies small, individual units of code, preferably in isolation from the rest of the system.

A unit can be:

- A function.
- A method.
- A class.
- A small component of business logic.

Example:

```python
def add(a: int, b: int) -> int:
    return a + b


def test_add():
    assert add(2, 3) == 5


test_add()
```

| Function | Purpose |
| --- | --- |
| `add()` | Application code |
| `test_add()` | Verifies the application code |

Instead of checking the result manually, the program performs the verification.

If the condition after `assert` evaluates to true, execution continues. If it evaluates to false, Python raises an `AssertionError`.

## 3. How Does a Unit Test Work?

A typical test checks whether the actual result matches the expected result.

```text
        Input
          |
          v
   Function / Method
          |
          v
     Actual Result
          |
          v
       Comparison <--- Expected Result
          |
     +----+----+
     v         v
   PASSED    FAILED
```

| Term | Meaning | Example |
| --- | --- | --- |
| Input | Data passed to the function | `2, 3` |
| Expected Result | The result we expect | `5` |
| Actual Result | The result returned by the function | `5` |
| Passed | The test succeeds | `5 == 5` |
| Failed | The test fails | `6 != 5` |

If the actual result matches the expected result, the test passes.

## 4. Why Do We Need Unit Tests?

Imagine that another developer accidentally changes our function:

```python
def add(a: int, b: int) -> int:
    return a - b
```

The test remains unchanged:

```python
def test_add():
    assert add(2, 3) == 5


test_add()
```

Running the test raises an exception:

```text
AssertionError
```

The test has detected a bug.

This is especially important in large projects, where a change to one component can break another.

### Benefits of Unit Testing

| Benefit | Description |
| --- | --- |
| Bug Detection | Helps identify defects in the code |
| Regression Prevention | Helps prevent previously fixed bugs from returning |
| Safe Refactoring | Allows developers to improve code with greater confidence |
| Documentation | Demonstrates the expected behavior of the code |
| Maintainability | Makes a project easier to maintain |
| Automation | Enables automatic verification of the application |

> Passing all tests does not guarantee that a program is free of bugs. Tests only verify the scenarios they cover.

## 5. Levels of Software Testing

Unit testing is only one of several levels of software testing.

### The Test Pyramid

```text
              /\
             /  \
            / E2E\
           /------\
          /        \
         /Integration\
        /--------------\
       /                \
      /    Unit Tests    \
     /____________________\
```

| Testing Level | What It Tests | Example |
| --- | --- | --- |
| Unit Testing | Individual units of code | Calculating an order total |
| Integration Testing | Interaction between components | Backend and PostgreSQL |
| End-to-End Testing (E2E) | A complete user scenario | Registration and checkout |

Unit tests usually form the largest part of the pyramid because they are relatively fast and easy to run. However, the appropriate balance depends on the application's architecture.

## 6. Practical Backend Example

Imagine that we are developing an online store.

The following function calculates the final price after applying a percentage discount:

```python
def calculate_discount(price: float, discount: float) -> float:
    return price - (price * discount / 100)
```

Let's write several simple tests:

```python
def test_regular_discount():
    assert calculate_discount(1000, 10) == 900


def test_zero_discount():
    assert calculate_discount(1000, 0) == 1000


def test_full_discount():
    assert calculate_discount(1000, 100) == 0


test_regular_discount()
test_zero_discount()
test_full_discount()

print("All tests passed!")
```

We have verified three different scenarios for the same function:

| Scenario | Price | Discount | Expected Result |
| --- | --- | --- | --- |
| Regular discount | 1000 | 10% | 900 |
| No discount | 1000 | 0% | 1000 |
| Full discount | 1000 | 100% | 0 |

Testing encourages developers to think not only about the implementation of a function, but also about how it behaves with different inputs.

## 7. Project Setup

Create a dedicated directory for learning:

```bash
mkdir python-testing-lab
cd python-testing-lab
code .
```

No additional libraries are required for this lesson.

## 8. Exercise

Create a file named `is_adult.py` and implement the following function:

```python
def is_adult(age: int) -> bool:
    return age >= 18
```

Write tests for the following scenarios:

| Age | Expected Result |
| --- | --- |
| 25 | `True` |
| 18 | `True` |
| 17 | `False` |
| 0 | `False` |

Here is a template for the first test:

```python
def test_adult():
    assert is_adult(25) == True
```

Write the remaining three tests yourself and call all four test functions.

Run the file from the directory where it is located:

```bash
python3 is_adult.py
```

If all checks pass, the program finishes without errors.

As an additional exercise, replace `>=` with `>` in the function and run the tests again. Which test detects the bug?

## 9. Review Questions

1. What is unit testing?
2. What is the difference between manual and automated testing?
3. What are expected and actual results?
4. How does unit testing differ from integration testing?
5. Does passing all tests guarantee that a program has no bugs?

---

**Next lesson:** Assertions in Python — the `assert` statement, `AssertionError`, custom error messages, and limitations.

