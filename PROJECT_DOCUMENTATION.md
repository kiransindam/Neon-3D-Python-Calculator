# Neon 3D Python Calculator — End-to-End Project Documentation

**Project:** Neon 3D Python Calculator  
**Application type:** Desktop GUI calculator  
**Language:** Python  
**GUI framework:** Tkinter  
**Level:** Beginner to intermediate  
**Target platforms:** Windows, macOS, and Linux (where Tkinter is available)

---

## Table of contents

1. [Introduction](#1-introduction)
2. [Project goals](#2-project-goals)
3. [Features and scope](#3-features-and-scope)
4. [Technology stack](#4-technology-stack)
5. [How the application works](#5-how-the-application-works)
6. [Project folder structure](#6-project-folder-structure)
7. [Prerequisites](#7-prerequisites)
8. [Step-by-step setup](#8-step-by-step-setup)
9. [Understanding the source code](#9-understanding-the-source-code)
10. [UI and interaction design](#10-ui-and-interaction-design)
11. [Calculation logic and input handling](#11-calculation-logic-and-input-handling)
12. [Testing the application](#12-testing-the-application)
13. [Troubleshooting](#13-troubleshooting)
14. [Packaging for Windows](#14-packaging-for-windows)
15. [Git and GitHub workflow](#15-git-and-github-workflow)
16. [Known limitations](#16-known-limitations)
17. [Future improvements](#17-future-improvements)
18. [Completion checklist](#18-completion-checklist)
19. [Conclusion](#19-conclusion)

---

## 1. Introduction

Neon 3D Python Calculator is a desktop calculator application developed using Python and Tkinter. It provides common arithmetic operations through a graphical user interface instead of requiring users to enter commands in a terminal.

The interface uses a dark background, bright cyan display text, custom-drawn buttons, layered shapes, highlights, and shadows. Hover and press states provide visual feedback when the user interacts with buttons.

The term **3D-style** describes the visual depth simulated by the button layers and shadows. The current application is a 2D Tkinter interface; it does not use a 3D rendering engine.

### Problem statement

A basic command-line calculator is useful for learning arithmetic logic, but it does not demonstrate how a user interacts with a desktop application. This project combines arithmetic functionality with GUI design and event-driven programming to create a more complete desktop experience.

### Project outcome

At the end of the project, the user should be able to launch a desktop calculator, enter expressions using a mouse or keyboard, view results, clear or edit input, and receive error feedback for invalid calculations.

---

## 2. Project goals

The main goals are to:

1. Build a working desktop calculator using Python.
2. Design a clean, modern, dark-themed interface.
3. Create custom buttons with simulated depth and visual feedback.
4. Support mouse and keyboard input.
5. Implement addition, subtraction, multiplication, and division.
6. Add percentage, decimal, clear, and backspace operations.
7. Handle invalid expressions and division by zero.
8. Organize the program using a Python class.
9. Use only Python's standard library for the core application.
10. Document the project so it can be maintained and extended.

---

## 3. Features and scope

### 3.1 Implemented features

| Feature | Description |
|---|---|
| Addition | Adds two or more numbers |
| Subtraction | Subtracts numbers |
| Multiplication | Multiplies numbers |
| Division | Divides numbers |
| Percentage | Divides the current expression's result by 100 |
| Decimal input | Supports decimal values |
| Clear | Clears the current expression |
| Backspace | Removes the last entered character |
| Equals | Evaluates the expression |
| Mouse interaction | Allows users to click calculator buttons |
| Keyboard interaction | Supports digits and common operators |
| Hover feedback | Changes button appearance when the pointer enters |
| Press feedback | Changes button appearance while a button is pressed |
| Error handling | Displays an error for invalid expressions or division by zero |

### 3.2 Scope of the first version

The first version is a basic calculator. It is not intended to be a scientific calculator, financial calculator, or graphing calculator. Features such as saved history, memory buttons, themes, and scientific functions are future enhancements.

---

## 4. Technology stack

| Technology | Use in the project |
|---|---|
| Python 3 | Main programming language |
| Tkinter | Creates the desktop window and widgets |
| Tkinter Canvas | Draws custom calculator buttons |
| `ast` | Parses arithmetic expressions safely |
| `operator` | Provides arithmetic operation functions |
| Object-oriented programming | Organizes application state and behavior |
| Git | Tracks source-code changes |
| GitHub | Hosts the project repository |
| PyInstaller (optional) | Packages the app as a Windows executable |

The calculator itself does not require third-party Python packages.

---

## 5. How the application works

The application follows an event-driven model. It creates the window and controls, then waits for a user action. A mouse click or keyboard event is passed to the relevant handler. The application updates the expression and display, or evaluates the expression when the user requests a result.

### 5.1 Application flow

```mermaid
flowchart TD
    A[Start Python program] --> B[Create Tkinter root window]
    B --> C[Initialize Calculator object]
    C --> D[Build display and button grid]
    D --> E[Wait for user input]
    E --> F{Input source}
    F -->|Mouse| G[Button event]
    F -->|Keyboard| H[Keyboard event]
    G --> I[Process calculator action]
    H --> I
    I --> J{Action}
    J -->|Number or operator| K[Update expression]
    J -->|Clear or backspace| L[Edit expression]
    J -->|Percentage| M[Calculate percentage]
    J -->|Equals| N[Evaluate expression]
    K --> O[Refresh display]
    L --> O
    M --> O
    N --> P{Valid calculation?}
    P -->|Yes| Q[Format and show result]
    P -->|No| R[Show error]
    Q --> E
    R --> E
    O --> E
```

### 5.2 Main application components

| Component | Responsibility |
|---|---|
| Root window | Hosts the desktop application |
| History/status label | Shows a short status or previous expression |
| Display label | Shows the current expression or result |
| Button grid | Organizes calculator controls |
| Canvas buttons | Draw custom button shapes and states |
| Calculator class | Holds state and coordinates application behavior |

---

## 6. Project folder structure

Use the following structure:

```text
Neon-3D-Calculator/
│
├── calculator.py
├── README.md
├── .gitignore
│
├── screenshots/
│   ├── calculator-home.png
│   └── calculator-interaction.png
│
├── DOCUMENTATION/
│   └── PROJECT_DOCUMENTATION.pdf
│
└── LICENSE
```

### File descriptions

- `calculator.py` — Main Python application.
- `README.md` — Short project introduction and instructions for the GitHub repository.
- `.gitignore` — Lists files and folders Git should not track.
- `screenshots/` —  screenshots Image.
- `DOCUMENTATION/` — Project documentation file.
- `LICENSE` — Defines how other people may use and redistribute the project.

The `screenshots/`, `tests/`, and `LICENSE` items are optional until they are created. Do not add empty or placeholder files just to match this structure.

---

## 7. Prerequisites

Before starting, prepare the following:

- A computer running Windows, macOS, or Linux.
- Python 3 installed.
- A code editor such as Visual Studio Code (optional).
- A terminal or command prompt.
- Git (only if you want to publish the project on GitHub).

### Check Python on Windows

Open Command Prompt and run:

```bash
py --version
```

If this command is not recognized, try:

```bash
python --version
```

### Check Python on macOS or Linux

```bash
python3 --version
```

### Check Tkinter

On Windows:

```bash
py -m tkinter
```

On macOS or Linux:

```bash
python3 -m tkinter
```

A small Tkinter test window should appear. If Tkinter is missing on Linux, install the Tkinter package supplied by your Linux distribution (commonly `python3-tk`).

---

## 8. Step-by-step setup

### Step 1 — Create the project directory

On Windows:

```bash
mkdir Neon-3D-Calculator
cd Neon-3D-Calculator
```

You can also create the folder manually using File Explorer.

### Step 2 — Open the project in an editor

If Visual Studio Code is installed:

```bash
code .
```

Otherwise, open the folder using your preferred editor.

### Step 3 — Create the Python file

Create a file named:

```text
calculator.py
```

The filename should match the command used to launch the application.

### Step 4 — Add the application source code

Paste the calculator implementation into `calculator.py` and save the file.

The source code should contain the `Calculator` class and the application entry point:

```python
if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()
```

This entry point creates the main window, initializes the calculator, and starts Tkinter's event loop.

### Step 5 — Run the application

Windows:

```bash
py calculator.py
```

macOS or Linux:

```bash
python3 calculator.py
```

The calculator window should open. If an error appears in the terminal, read the error message and check the troubleshooting section.

### Step 6 — Test basic operations

Try the following:

- `10 + 20 =` should produce `30`.
- `50 - 20 =` should produce `30`.
- `5 × 6 =` should produce `30`.
- `100 ÷ 4 =` should produce `25`.
- `2.5 + 1.5 =` should produce `4`.

### Step 7 — Add the project documentation files

Create `README.md` for the repository overview and `.gitignore` to exclude temporary files, caches, build output, and local secrets.

Keep the longer step-by-step documentation in a separate file such as `docs/PROJECT_DOCUMENTATION.md` if you want both a concise README and a detailed project manual.

---

## 9. Understanding the source code

The source code is organized around one main class: `Calculator`.

### 9.1 Imports

The application uses Tkinter for the GUI. The calculation function imports `ast` and `operator` to parse and evaluate supported arithmetic operations.

Example:

```python
import tkinter as tk
```

The calculation method can import its arithmetic helpers locally:

```python
import ast
import operator
```

### 9.2 Calculator class

```python
class Calculator:
    def __init__(self, root):
        self.root = root
        self.expr = ""
        self.result = "0"
        self.finished = False
```

The class stores the main window and the calculator's current state.

- `self.root` refers to the Tkinter window.
- `self.expr` stores the current expression.
- `self.result` stores the formatted result.
- `self.finished` indicates whether the last action completed a calculation.

### 9.3 Window initialization

The constructor sets the window title, dimensions, resize behavior, and background color. It then creates the display and button grid.

### 9.4 Button creation

The `make_button()` method creates a Canvas widget for each button. It assigns colors according to the button's purpose and binds pointer events.

The button uses separate visual states:

- Normal — default button appearance.
- Hover — pointer is over the button.
- Pressed — mouse button is held down.

### 9.5 Drawing button states

The nested `draw()` function redraws the button using layered shapes. The darker lower layer simulates depth. The upper layer changes color during hover and shifts slightly during a press.

This creates a 3D-style appearance without requiring a 3D graphics library.

### 9.6 Display update

The `show()` method updates the display label with the latest expression or result. It also changes the font size when the displayed text becomes longer.

### 9.7 Action handling

The `action()` method handles commands such as:

- Clear
- Backspace
- Equals
- Percentage
- Digits
- Decimal point
- Arithmetic operators

It updates the expression and asks the display to refresh.

### 9.8 Expression evaluation

The `calculate()` method parses an expression with `ast.parse()` and only permits explicitly supported numeric and arithmetic node types.

This is safer than using `eval()` on user input because unsupported Python expressions are rejected.

### 9.9 Keyboard handling

The `keyboard()` method maps keyboard keys to calculator actions. For example:

- Enter maps to equals.
- Backspace maps to delete.
- Escape maps to clear.
- Digits and supported operators are passed to the action handler.

### 9.10 Application entry point

The final lines create the Tkinter root window, initialize the calculator, and start the event loop. The event loop keeps the interface responsive and waits for user interactions.

---

## 10. UI and interaction design

### 10.1 Visual direction

The design uses a dark futuristic style with cyan highlights. It aims to make the display prominent and keep the buttons visually distinct.

### 10.2 Color palette

| UI element | Hex color |
|---|---|
| Main background | `#10131d` |
| Display panel | `#191e2c` |
| Accent/display text | `#00d9ff` |
| Number buttons | `#252b3b` |
| Operator buttons | `#273d58` |
| Clear/backspace buttons | `#492d40` |
| Main text | `#f4f7ff` |

### 10.3 Interaction principles

- Use a large, right-aligned display for readable results.
- Keep buttons consistently sized and spaced.
- Use different colors for number, operator, and clear controls.
- Give immediate visual feedback on hover and press.
- Keep the interface uncluttered.
- Ensure keyboard input is available as an alternative to mouse input.

### 10.4 What “3D interaction” means in this version

The current implementation simulates depth using Canvas shapes, highlights, darker lower layers, and small positional changes. It does not provide real 3D rotation, perspective, or a 3D scene.

For true 3D effects, a future version would need a graphics framework or rendering engine.

---

## 11. Calculation logic and input handling

### 11.1 Supported arithmetic operators

| Operator | Meaning | Example |
|---|---|---|
| `+` | Addition | `8 + 2` |
| `-` | Subtraction | `8 - 2` |
| `*` | Multiplication | `8 * 2` |
| `/` | Division | `8 / 2` |

The visual symbols `×` and `÷` are converted to Python's `*` and `/` before evaluation.

### 11.2 Percentage behavior

In the current implementation, pressing `%` evaluates the current expression and divides the result by 100.

For example:

```text
200 → % → 2
```

This is a simple percentage conversion. It does not implement every convention used by commercial calculators for expressions such as `200 + 10%`.

### 11.3 Safe evaluation

The calculation function should only accept:

- Numeric constants.
- Supported binary arithmetic operations.
- Supported unary negative values.

Unsupported syntax should raise an error instead of being executed.

### 11.4 Division by zero

Division by zero is caught by the action handler and shown as a calculation error. The application should not crash because of this input.

### 11.5 Number formatting

The formatting method limits unnecessary trailing digits by using a compact numeric representation. For financial or precision-sensitive use, a future version should define an explicit decimal precision policy.

---

## 12. Testing the application

Testing checks whether the calculator produces the expected result and responds correctly to user actions.

### 12.1 Manual test cases

| Test | Input/action | Expected behavior |
|---|---|---|
| Addition | `10 + 20 =` | Displays `30` |
| Subtraction | `50 - 20 =` | Displays `30` |
| Multiplication | `5 × 6 =` | Displays `30` |
| Division | `100 ÷ 4 =` | Displays `25` |
| Decimal | `2.5 + 1.5 =` | Displays `4` |
| Percentage | `200 %` | Displays `2` |
| Clear | Press `C` | Resets display to `0` |
| Backspace | Enter `123`, press `⌫` | Removes final digit |
| Division by zero | `10 ÷ 0 =` | Shows an error |
| Keyboard | Type `12+3`, press Enter | Displays `15` |

### 12.2 UI tests

Check the following manually:

1. The window opens at the expected size.
2. All buttons are visible.
3. Buttons do not overlap.
4. Hover feedback works.
5. Press feedback works.
6. The display remains readable for longer expressions.
7. Keyboard shortcuts work.
8. The window remains responsive after errors.

### 12.3 Automated testing recommendation

The calculation logic should ideally be separated from the GUI so it can be tested without opening a desktop window. A future `tests/test_calculations.py` file can contain unit tests for arithmetic, invalid input, and division by zero.

---

## 13. Troubleshooting

### Problem: Python was not found

**Possible cause:** Python is not installed or the PATH configuration is missing.

**Solution:**

1. Install Python from [python.org](https://www.python.org/downloads/).
2. On Windows, enable **Add Python to PATH** during installation.
3. Reopen Command Prompt.
4. Run `py --version`.
5. Launch the app with `py calculator.py`.

### Problem: `py` is not recognized

Try:

```bash
python --version
```

If neither command works, repair the Python installation and PATH settings.

### Problem: No module named `tkinter`

Tkinter may not be installed with the Python distribution.

- On Windows, use a standard Python installer that includes Tcl/Tk.
- On Linux, install the distribution's Tkinter package.
- On macOS, check that the Python installation includes a compatible Tk framework.

### Problem: The calculator window does not open

Check that:

- You are running the command from the project folder.
- The file is named `calculator.py`.
- The source code has been saved.
- The terminal error message has been reviewed.

### Problem: A button is missing or overlaps another button

Check the row and column assignments in the button-grid layout. A button that spans two columns must not share those columns with another button in the same row.

### Problem: A calculation displays an error

Check that the expression is complete and contains supported operators. Also verify that the denominator is not zero.

---

## 14. Packaging for Windows

PyInstaller can package the Python program into an executable.

### Step 1 — Install PyInstaller

```bash
py -m pip install pyinstaller
```

### Step 2 — Build the executable

Run this command from the project directory:

```bash
py -m PyInstaller --onefile --windowed calculator.py
```

### Step 3 — Find the executable

The executable should be created at:

```text
dist/calculator.exe
```

### Step 4 — Test the executable

1. Open the `dist` folder.
2. Double-click `calculator.exe`.
3. Test the main arithmetic operations.
4. Test keyboard and mouse interactions.
5. Test the app on another compatible Windows computer if possible.

The executable is built for the operating system and architecture used for packaging. Build separately for other operating systems.

---

## 15. Git and GitHub workflow

Git tracks changes to the project. GitHub hosts the repository online.

### Step 1 — Initialize Git

```bash
git init
```

### Step 2 — Review files

```bash
git status
```

Confirm that temporary files and build folders are ignored by `.gitignore`.

### Step 3 — Stage the project

```bash
git add .
```

### Step 4 — Commit the files

```bash
git commit -m "Initial Neon 3D Calculator project"
```

### Step 5 — Create a GitHub repository

Create a repository named:

```text
Neon-3D-Python-Calculator
```

Copy its repository URL.

### Step 6 — Connect the local repository

Replace the placeholder URL with the actual URL copied from GitHub:

```bash
git branch -M main
git remote add origin https://github.com/kiransindam/Neon-3D-Python-Calculator.git
git push -u origin main
```

### Step 7 — Update the project later

After making changes:

```bash
git add .
git commit -m "Improve calculator interface"
git push
```

Do not commit passwords, API keys, personal tokens, virtual environments, or generated build files.

---

## 16. Known limitations

The first version has the following limitations:

1. The interface simulates 3D depth rather than rendering actual 3D objects.
2. It provides basic arithmetic, not scientific calculations.
3. Calculation history is not permanently saved.
4. Percentage means the current expression's result divided by 100.
5. The UI has a fixed initial window size.
6. Automated tests are not included in the basic implementation.
7. Very long expressions may need improved display and input handling.

These are known scope limitations, not necessarily defects.

---

## 17. Future improvements

Potential enhancements for later versions include:

### Version 2.0 — UI and interaction

- Smoother button animations.
- Improved shadows and lighting effects.
- More polished display transitions.
- Responsive window layout.
- Optional sound feedback.

### Version 3.0 — Calculator functionality

- Scientific operations.
- Parentheses and operator precedence controls.
- Memory functions.
- Improved percentage behavior.
- More precise numeric handling.

### Version 4.0 — Personalization and persistence

- Light and dark themes.
- Custom accent colors.
- Saved calculation history.
- Exportable history.
- User preferences.

### Version 5.0 — Distribution

- Application icon.
- Installer.
- Version information.
- Automated tests.
- Release packages.

---

## 18. Completion checklist

Use this checklist to track the project:

- [ ] Python installed and verified.
- [ ] Tkinter tested.
- [ ] Project folder created.
- [ ] `calculator.py` created.
- [ ] Calculator source code added.
- [ ] Application launches successfully.
- [ ] All arithmetic operations tested.
- [ ] Percentage behavior tested.
- [ ] Clear and backspace tested.
- [ ] Keyboard support tested.
- [ ] Hover and press effects tested.
- [ ] Invalid input and division by zero tested.
- [ ] Button layout checked for overlap.
- [ ] `README.md` created.
- [ ] `.gitignore` created.
- [ ] Screenshots added, if available.
- [ ] Git repository initialized.
- [ ] GitHub repository published.
- [ ] Windows executable built, if required.
- [ ] Executable tested on the target system.

---

## 19. Conclusion

Neon 3D Python Calculator is a practical desktop development project that combines Python programming, Tkinter GUI development, event handling, arithmetic processing, and visual interaction design.

The project is suitable for learning how a desktop application is structured, how user input is processed, how a graphical interface responds to events, and how a Python project can be documented and published.

The first version provides a foundation for future improvements such as scientific calculations, persistent history, theme customization, more advanced animation, and application packaging.

---

## Author and repository

**Author:** Kiran Sindam  
**GitHub:**  https://github.com/kiransindam/Neon-3D-Python-Calculator  
**Repository:** Neon-3D-Python-Calculator

Replace the author and GitHub placeholders with your actual details before publishing.
