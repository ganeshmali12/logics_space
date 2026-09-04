# Functions in Python — Example Repo

Companion code repo for the "Functions — Basics, Scope & Defaults" session.
Every example is a standalone `.py` file you can open and run directly —
no setup needed beyond Python itself.

## How to use this in class

1. Open a file, read the comments at the top (they explain what it teaches).
2. Run it: `python filename.py`
3. Files marked **"WILL CRASH ON PURPOSE"** are meant to show a real error
   message — run them, read the error together, then open the paired
   "CORRECT" file to see the fix.
4. Files with a `TRY IT YOURSELF` comment block are where students should
   pause and write their own code before moving on.

## Folder structure

```
01_basics/                     Defining and calling functions, parameters
02_return_vs_print/            The #1 beginner confusion, wrong vs right
03_grade_calculator/           Rebuilding last session's example as a function
04_default_arguments/          Fallback values for parameters
05_keyword_arguments/          Passing arguments by name
06_scope/                      Local vs global variables (including the
                                classic UnboundLocalError bug)
07_exercises/                  Practice problems, solve inline in the file
```

## Suggested run order (matches the session flow)

1. `01_basics/01_greet.py`
2. `01_basics/02_greet_with_name.py`
3. `01_basics/03_add_numbers.py`
4. `02_return_vs_print/01_wrong_using_print.py`  ← let it crash, discuss why
5. `02_return_vs_print/02_correct_using_return.py`
6. `03_grade_calculator/grade_calculator.py`
7. `04_default_arguments/01_default_greet.py`
8. `04_default_arguments/02_billing_with_default_discount.py`
9. `05_keyword_arguments/keyword_args.py`
10. `06_scope/01_local_variable_error.py`  ← let it crash, discuss why
11. `06_scope/02_global_variable_read.py`
12. `06_scope/03_global_variable_modify_WRONG.py`  ← let it crash, discuss why
13. `06_scope/04_global_variable_modify_CORRECT.py`
14. `07_exercises/exercises.py`  ← students solve during/after class

## Companion document

Pair this repo with the **Functions_Basics_Scope_Defaults.docx** handout
for the full written explanations — the repo is the "run it yourself"
counterpart to that document.
