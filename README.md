## T-113-VLN1 — Practical Project 1 (2026)
### Group 2

---

# Greatest Library System (G.Lib-S)

**Group 2 Library System** is a command-line application for managing a small library chain. Librarians use it to register members, add books and physical copies, and record loans and returns across branches. All data is stored in JSON files, so no database server is needed.

## Group members

| Name                           | GitHub username                |
| ------------------------------ | ------------------------------ |
| Ágúst Már Þórðarson            | `GustiKall`                    |
| Birkir Emil Ásdísarson         | `BirkirEmil`                   |
| Iðunn Hrafnkelsdóttir          | `IdunnHrafnkels`               |
| Karolina Staselyte             | `KarolinaStaselyte-creator`    |
| Ragnheiður M. Bergsveinsdóttir | `millabergsveinsdottir-design` | 


## Setup and running the project

### Prerequisites


- **Python 3.15 or newer.** Check your version:

  ```bash
  python3 --version
  ```

  On Windows, use `py --version` (and `py` instead of `python3` in the commands below).

- **Git**, to clone the repository.

---

### 1. Clone the repository

```bash
git clone https://github.com/Verklegt-1-2026/group2-vln1-2026.git
cd group2-vln1-2026
```


### 2. Run the program

Run the program from the **repository root**, the data files are found in:

```bash
python3 src/main.py
```

The main menu appears in the terminal. Type the number or letter of an option
and press **Enter**. Choose `q` to go back by one or quit the program if in the main menu.

```
┌────────────┬───────────────────────────────────────────────────────┐
│            │   Press 'q' at any point to go back                   │
│    /-/|    ├───────────────────────────────────────────────────────┤
│   /_/ |    │   Greatest Library System                             │
│   | |/|    │   Get a Glimpse With G.Lib-S                          │
│   |^| |    │                                                       │
│   |_|/     │   Main Menu                                           │
│            │                                                       │
└────────────┴───────────────────────────────────────────────────────┘

Welcome, what do you want to do?

[1] Member
[2] Books 
[3] Loans 
[4] Reservations
[5] Branches
[6] Fines
```


### Troubleshooting

- **`python3: command not found`** — Python is not installed or not on your PATH.
  On Windows, try `py` instead.
- **`ModuleNotFoundError`** — make sure you run the command from the repository
  root, and that the virtual environment is activated if you created one.
- **`FileNotFoundError` for a `.json` file** — the program expects the `data/`
  folder in the repository root. Check that you are not running it from inside `src/`.

## Project structure

```
group2-vln1-2026/
├── README.md
├── dataFiles/                # JSON files holding the stored data, scripts and CSV example data
│   ├── authorData.py
│   ├── authors.json
│   ├── bookData.json
│   ├── bookData.py
│   ├── books.csv
│   ├── branchData.json
│   ├── branchData.py
│   ├── branches.csv
│   ├── copies.csv
│   ├── copies.json
│   ├── copies.py
│   ├── memberData.py
│   ├── members.csv
│   ├── members.json
│   └── reservations.json
├── docs/
│   ├── design_report.pdf
│   ├── team_contract.md
│   ├── team_contract.pdf
│   └── project_diary/
└── src/
    ├── main.py              # Entry point: starts the main menu
    ├── ui/                  # Menus and user input/output
    ├── logic/               # Rules and validation (e.g. )
    ├── data/                # Reading and writing the JSON files
    └── models/              # Classes such as Book, Member and Loan

```

The code follows a layered design: the **UI layer** only talks to the
**logic layer**, and only the logic layer talks to the **data layer**. Model
classes are shared by all layers.

## Design report

See [docs/Design-report_Group-2_11-dec.pdf](./docs/Design-report_Group-2_11-dec.pdf).
