# Neon 3D Python Calculator

A modern desktop calculator built with **Python and Tkinter**, featuring a dark neon interface, custom-drawn 3D-style buttons, hover and press feedback, and keyboard support.

> The 3D appearance is simulated with layered shapes, highlights, and shadows. This is a lightweight 2D desktop UI, not a real-time 3D rendering application.

## Features

- Addition, subtraction, multiplication, and division
- Percentage operation
- Clear (`C`) and backspace (`⌫`)
- Decimal number support
- Mouse and keyboard input
- Custom-drawn buttons with hover and pressed states
- Dark theme with cyan accents
- Basic error handling, including division by zero
- Safe arithmetic expression evaluation using Python's `ast` module rather than `eval()`

## Preview

Add screenshots of your application to the `screenshots/` folder, then uncomment and update the image below:

<!--
![Neon 3D Calculator](screenshots/calculator-home.png)
-->

## Requirements

- Python 3.9 or later recommended
- Tkinter (usually included with standard Python installations)

No third-party packages are required for the calculator itself.

## Project structure

```text
Neon-3D-Calculator/
├── calculator.py
├── README.md
├── screenshots/
│   └── calculator-home.png
└── .gitignore
```

The `screenshots/` folder and image are optional. Create them when you have screenshots to add.

## Installation and setup

### 1. Install Python

Download Python from [python.org](https://www.python.org/downloads/).

On Windows, select **Add Python to PATH** during installation.

### 2. Clone the repository

```bash
git clone https://github.com/kiransindam/Neon-3D-Python-Calculator
cd Neon-3D-Calculator
```

Alternatively, download the repository ZIP from GitHub and extract it.

### 3. Check Python

On Windows:

```bash
py --version
```

On macOS or Linux:

```bash
python3 --version
```

### 4. Run the calculator

On Windows:

```bash
py calculator.py
```

On macOS or Linux:

```bash
python3 calculator.py
```

If the `tkinter` module is unavailable on Linux, install your distribution's Tkinter package (often named `python3-tk`) and try again.

## How to use

1. Launch the application.
2. Enter numbers using the on-screen buttons or keyboard.
3. Select an arithmetic operator.
4. Enter the next number.
5. Press `=` or `Enter` to calculate.
6. Use `C` or `Escape` to clear the expression.
7. Use `⌫` or `Backspace` to remove the last character.

### Supported operations

| Operation | Button | Example |
|---|---:|---|
| Addition | `+` | `10 + 20 = 30` |
| Subtraction | `-` | `50 - 20 = 30` |
| Multiplication | `×` | `5 × 6 = 30` |
| Division | `÷` | `100 ÷ 4 = 25` |
| Percentage | `%` | `200 % = 2` |
| Decimal | `.` | `2.5 + 1.5 = 4` |

**Percentage behavior:** The current implementation calculates the current expression and divides the result by 100. For example, entering `200` and pressing `%` produces `2`.

## Keyboard shortcuts

| Key | Action |
|---|---|
| `0`–`9` | Enter a digit |
| `.` | Decimal point |
| `+`, `-`, `*`, `/` | Arithmetic operators |
| `%` | Percentage |
| `Enter` | Calculate |
| `Backspace` | Delete the last character |
| `Escape` | Clear |

## Design and UI/UX

The interface uses a dark background and cyan accent color to create a futuristic calculator appearance.

| Element | Color |
|---|---|
| Main background | `#10131d` |
| Display panel | `#191e2c` |
| Accent | `#00d9ff` |
| Number buttons | `#252b3b` |
| Operator buttons | `#273d58` |
| Clear/backspace buttons | `#492d40` |
| Main text | `#f4f7ff` |

Buttons are drawn on Tkinter Canvas widgets. Layered shapes simulate depth, while pointer events change the button appearance on hover and press.

## Project architecture

The application is organized around a `Calculator` class.

| Method | Responsibility |
|---|---|
| `__init__()` | Creates the window, display, and button grid |
| `make_button()` | Creates custom interactive buttons |
| `draw()` | Renders button states |
| `action()` | Handles calculator commands |
| `show()` | Updates the display |
| `calculate()` | Safely evaluates supported arithmetic expressions |
| `format_number()` | Formats numeric results |
| `keyboard()` | Handles keyboard events |

## Testing

Try these cases after launching the application:

| Test | Input | Expected result |
|---|---|---:|
| Addition | `10 + 20` | `30` |
| Subtraction | `50 - 20` | `30` |
| Multiplication | `5 × 6` | `30` |
| Division | `100 ÷ 4` | `25` |
| Decimal | `2.5 + 1.5` | `4` |
| Percentage | `200 %` | `2` |
| Division by zero | `10 ÷ 0` | Error handling |
| Backspace | `123`, then `⌫` | `12` |
| Clear | Press `C` | `0` |

## Build a Windows executable (optional)

You can package the application using PyInstaller.

Install PyInstaller:

```bash
py -m pip install pyinstaller
```

Build the executable from the project directory:

```bash
py -m PyInstaller --onefile --windowed calculator.py
```

The executable will be created at:

```text
dist/calculator.exe
```

Test the generated executable on the target Windows environment before sharing it.

## Known limitations

- The interface uses simulated 3D effects, not a 3D graphics engine.
- The current UI is designed as a basic calculator, not a scientific calculator.
- Calculation history is not saved between sessions.
- Percentage is implemented as expression-result divided by 100.
- The calculator's current button layout and behavior should be tested on the target operating system and display scaling.

## Future improvements

- Scientific mode (square root, powers, trigonometry, and logarithms)
- Persistent calculation history
- Light and dark themes
- Smoother transitions and additional visual effects
- Sound feedback with an optional mute setting
- Improved responsive layout and accessibility
- Automated unit tests
- Installer and application icon

## Contributing

Contributions and suggestions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Make and test your changes.
4. Commit your changes with a clear message.
5. Open a pull request describing the update.

## License

Choose a license before publishing or redistributing the project. For example, you may use the [MIT License](https://opensource.org/license/mit/) by adding a `LICENSE` file containing its terms.

## Author

**Your Name**

- GitHub: [GitHub Profile](https://github.com/kiransindam)

---

If you find this project useful, consider giving the repository a star.
