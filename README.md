# Student Grade Book with Classes

A beginner-friendly Python grade book application built with object-oriented programming for a sample class of 12 students across 4 courses. It uses `Student`, `Course`, and `GradeBook` classes to validate marks, calculate student and course averages, assign letter grades from a configurable grading table, and persist all records in readable JSON.

**Workora Python Development — Task 3**

## Features

- Model students, courses, and the full grade book with dedicated Python classes (`Student`, `Course`, `GradeBook`).
- Enrol students in courses while preventing duplicate roll numbers and duplicate course codes.
- Record marks from `0` to `100` (with later marks for the same course replacing earlier ones) and reject invalid values such as out-of-range numbers, strings, or booleans.
- Calculate student and course averages rounded to two decimal places, ignoring missing marks for absent or unenrolled students.
- Convert averages into grades (`A+` through `F`) using `GRADE_TABLE`.
- Save and load the complete grade book using Python's built-in `json` module.
- Print a full class report, view an individual student's report card, or record a new mark from the command line via `report.py`.
- Verify all behavior with automated unit tests (`unittest`) and the task checker (`check.py`).

## Requirements

- **Python 3.10 or newer** (tested on Python 3.14.2)
- **Standard library only** — no third-party packages are required (`json`, `math`, `argparse`, `pathlib`, `collections`, `unittest`).

## Installation & How to Run

1. Clone the repository and open the project directory:

```bash
git clone https://github.com/venu4340/student-grade-book-with-classes-.git
cd student-grade-book-with-classes-
```

2. Verify your Python version:

```bash
python --version
```

3. Run the CLI commands from the project root:

Show the full class report:

```bash
python report.py data/class-bsc-cs-sem3.json
```

Show one student's report card:

```bash
python report.py data/class-bsc-cs-sem3.json --student R07
```

Record a mark and save the JSON file:

```bash
python report.py data/class-bsc-cs-sem3.json --add R07 DB 64
```

Run the task checker:

```bash
python check.py
```

## Classes Overview

### `Student`
Represents a single student and owns their mark validation and average calculations:
- **Attributes:** `roll_no` (string), `name` (string), `marks` (`dict[str, float]` mapping course code to mark).
- **Methods:**
  - `add_mark(course_code, mark)`: validates that `course_code` is non-empty and `mark` is a finite `int` or `float` (not `bool`) between `0` and `100`, then records or updates the mark.
  - `average()`: returns the mean of all recorded marks rounded to 2 decimal places, or `None` if no marks exist yet.
  - `grade()`: passes `average()` to `grade_for()`, or returns `None` when the student has no marks.
  - `to_dict()` / `from_dict(data)`: serializes the student to a plain dictionary and reconstructs a `Student` instance while re-validating every mark through `add_mark()`.

### `Course`
Represents a course and references the `Student` instances enrolled in it:
- **Attributes:** `code` (string), `title` (string), `students` (`list[Student]`).
- **Methods:**
  - `enrol(student)`: adds a `Student` to the course and raises `ValueError` if a student with the same `roll_no` is already enrolled.
  - `add_mark(roll_no, mark)`: locates the enrolled student by `roll_no` and calls `student.add_mark(self.code, mark)`.
  - `average()`: computes the mean mark across enrolled students who have a mark for this course (rounded to 2 decimal places), or `None` if no marks exist yet.
  - `to_dict()`: returns `{'code': ..., 'title': ..., 'roll_nos': [...]}`.

### `GradeBook`
Coordinates the entire class roster and JSON persistence:
- **Attributes:** `name` (string), `students` (`dict[str, Student]`), `courses` (`dict[str, Course]`).
- **Methods:** `add_student()`, `add_course()`, `to_dict()`, `from_dict()`, `save(path)`, and `load(path)`.

## JSON Storage

Data is persisted in `data/class-bsc-cs-sem3.json` using Python's `json` module with `indent=2` formatting so diffs remain human-readable:

- **`name`**: title of the grade book.
- **`students`**: list of student objects (`roll_no`, `name`, `marks`). Each student is stored once.
- **`courses`**: list of course objects (`code`, `title`, `roll_nos`). Courses store only enrolled student roll numbers rather than duplicating student records.

When `GradeBook.load(path)` reads a JSON file, `Student.from_dict()` passes every stored mark through `add_mark()`, ensuring invalid or corrupted marks in JSON files are rejected on load.

## Grading Table

| Minimum average | Grade | Description |
|---:|:---:|---|
| 90 | A+ | Outstanding |
| 80 | A | Excellent |
| 70 | B | Very good |
| 60 | C | Good |
| 50 | D | Fair |
| 40 | E | Pass |
| 0 | F | Not yet passed |

Marks and averages must be between `0` and `100`. A student with no marks has no average or grade yet (`-`).

## Running Unit Tests

The `test_gradebook.py` file includes 7 `unittest` test cases covering grade boundaries (`grade_for(90)`), student average calculation, invalid mark rejection (`assertRaises(ValueError)`), missing marks, mark replacement, course averages ignoring missing marks, and JSON save/load round-tripping.

Run all unit tests:

```bash
python -m unittest -v
```

Run the 13 verification checks:

```bash
python check.py
```

## Sample Program Output

```text
$ python report.py data/class-bsc-cs-sem3.json
B.Sc. Computer Science, semester 3 (made-up practice data): 12 students, 4 courses

Roll  Name               DS    DB    OS    DM  Average  Grade
R01   Aarav Mehta        88    92    79    95    88.50  A
R02   Diya Nair          98    95    91    97    95.25  A+
R03   Kabir Joshi        45    52    61    48    51.50  D
R04   Ananya Rao         72    68    85          75.00  B
R05   Vihaan Gupta       35    41    38    44    39.50  F
R06   Ishita Banerjee    81    77    88    90    84.00  A
R07   Rohan Das          66     -    59    71    65.33  C
R08   Sara Thomas        90    89    92          90.33  A+
R09   Arjun Pillai       58    63    55    49    56.25  D
R10   Meera Iyer       79.5    84    76    80    79.88  B
R11   Kunal Shah         40    42    45    39    41.50  E
R12   Zoya Khan           -     -     -     -        -  -
      Course average  68.41 70.30 69.91 68.11

  DS  Data Structures        top Diya Nair (98), 1 without a mark
  DB  Databases              top Diya Nair (95), 2 without a mark
  OS  Operating Systems      top Sara Thomas (92), 1 without a mark
  DM  Discrete Mathematics   top Diya Nair (97), 1 without a mark

Grades: A+ 2, A 2, B 2, C 1, D 2, E 1, F 1
```

## Screenshots

### Class Report & Student Report Card
![Class Report and Student Report Card](screenshot.png)

### Unit Tests & Verification Checks
![Unit Tests and Verification Checks](screenshot-tests.png)

## What This Project Taught Me

This project helped me practice object-oriented programming by separating students, courses, and the grade book into clean classes with clear responsibilities. I also learned how to validate numeric inputs safely (including rejecting booleans and non-finite values), calculate averages while handling missing entries, serialize and reload structured data with JSON, and verify edge cases with Python's `unittest` framework.
