# CSC 3201 Compiler Construction — Assignment (IRR-4 Mini Compiler)
## Optimizing Back End and Complete Mini Compiler for the Irrigation Rule Language

- **Student:** Muhammad Haseeb Raza
- **Registration No.:** 2412131
- **Course:** CSC 3201 Compiler Construction (BS CS, Semester 5, Section A)
- **Instructor:** Mr. Allam Tunio
- **Target Machine:** IRR-4 (4 general-purpose registers: `R0`, `R1`, `R2`, `R3`)

### Folder Structure
- `src/`: Compiler implementation (`compiler.py`) and test suite driver (`make_tests.py`)
- `tests/`: 5 irrigation rule test cases (`test1.ir` – `test5.ir`) and generated `test_results.txt`
- `Report/`: Original Word report (`Compiler_Construction_Assignment_Haseeb_Raza.docx`) and Markdown summary (`Design_report.md`)

### How to Run in VS Code Terminal
1. Run the built-in compiler demo directly:
   ```bash
   python src/compiler.py
   ```
2. Run all 5 `.ir` test files and regenerate `tests/test_results.txt`:
   ```bash
   python src/make_tests.py
   ```
