# Lab 5 – Reflection: Static Code Analysis

### 1. What is static code analysis, and why is it important?

Static code analysis examines source code without executing it to identify potential bugs, security vulnerabilities, and coding-style issues. It helps improve code quality, reliability, security, and maintainability at an early stage of development.

### 2. What is the difference between Pylint, Bandit, and Flake8?

- **Pylint:** Identifies code-quality issues, logical problems, naming violations, and missing documentation.
- **Bandit:** Detects potential security vulnerabilities and unsafe coding practices.
- **Flake8:** Checks Python code for formatting and PEP 8 style violations.

Using all three tools provides a more comprehensive analysis of the program.

### 3. What were the major issues identified in the museum catalog program, and how were they fixed?

The initial analysis identified SQL injection risks caused by string-based SQL queries, a hardcoded password, and unsafe subprocess usage. Other issues included missing docstrings, incorrect function naming, unused imports, and formatting violations. These were addressed using parameterized SQL queries, removing unnecessary or unsafe code, improving documentation, following snake_case naming conventions, and correcting formatting.

### 4. How did static code analysis improve the program?

Static analysis helped identify problems that were not immediately visible during normal program execution. After fixing the reported issues, the program achieved a Pylint score of 10.00/10, Bandit reported no security issues, and Flake8 reported no formatting errors. This demonstrated how static analysis improves code quality, security, readability, and maintainability.