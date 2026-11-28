# Lab 5 – Static Code Analysis: Issues Found

| Issue | Type | Line(s) | Description | Fix Approach |
|---|---|---:|---|---|
| SQL Injection (B608) | Security – Medium | 11 | SQL query was constructed using string concatenation, allowing potentially unsafe input. | Replaced string concatenation with parameterized SQL queries. |
| Hardcoded Password (B105) | Security – Low | 7 | Curator password was stored directly in the source code. | Removed the hardcoded password. |
| Unsafe Subprocess (B602, B607, B404) | Security – Low | 3, 37 | Used subprocess with `shell=True` and a partial executable path. | Removed the subprocess call and used a safer backup notification. |
| Missing Docstrings (C0114, C0116) | Code Quality | 1, 10, 15, 24, 31, 36 | Module and functions lacked documentation. | Added module and function docstrings. |
| Invalid Function Naming (C0103) | Code Quality | 10, 15, 24, 31, 36 | Function names did not follow snake_case convention. | Renamed functions using snake_case. |
| Unused Import (F401, W0611) | Code Quality | 2 | The datetime module was imported but never used. | Removed the unused import. |
| Long Lines (C0301, E501) | Formatting | 6, 11, 16, 26, 32 | Several lines exceeded recommended length limits. | Split long statements across multiple lines. |
| Missing Whitespace (E225) | Formatting | 25 | Missing whitespace around an operator. | Corrected spacing. |
| Unnecessary Else (R1705) | Code Quality | 17 | An unnecessary else followed a return statement. | Removed the else block. |

## Result

All identified Bandit issues were resolved, Flake8 reported no errors, and the final Pylint score was 10.00/10.