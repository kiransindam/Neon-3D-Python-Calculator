import tkinter as tk

BG = "#10131d"
PANEL = "#191e2c"
TEXT = "#f4f7ff"
ACCENT = "#00d9ff"


class Calculator:
    def __init__(self, root):
        self.root = root
        root.title("Neon | 3D Calculator")
        root.geometry("400x610")
        root.resizable(False, False)
        root.configure(bg=BG)

        self.expr = ""
        self.result = "0"
        self.finished = False

        self.history = tk.Label(
            root, text="READY", bg=BG, fg="#8290aa",
            font=("Segoe UI", 11), anchor="w"
        )
        self.history.pack(fill="x", padx=24, pady=(20, 0))

        self.display = tk.Label(
            root, text="0", bg=PANEL, fg=ACCENT,
            font=("Segoe UI", 34, "bold"), anchor="e",
            padx=16, pady=14
        )
        self.display.pack(fill="x", padx=20, pady=14)

        self.pad = tk.Frame(root, bg=BG)
        self.pad.pack(fill="both", expand=True, padx=20, pady=(0, 20))

        keys = [
            ["C", "⌫", "%", "÷"],
            ["7", "8", "9", "×"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "="]
        ]

        for r in range(5):
            self.pad.rowconfigure(r, weight=1)
        for c in range(4):
            self.pad.columnconfigure(c, weight=1)

        for r, row in enumerate(keys):
            for c, key in enumerate(row):
                span = 2 if key == "0" else 1
                col = 1 if r == 4 and key == "." else (
                    2 if r == 4 and key == "=" else c
                )
                self.make_button(key, r, col, span)

        root.bind("<Key>", self.keyboard)

    def make_button(self, key, row, col, span):
        if key == "=":
            base, light, dark = "#00c7eb", "#65edff", "#007eaa"
            fg = "#07151d"
        elif key in ["÷", "×", "-", "+", "%"]:
            base, light, dark = "#273d58", "#395a78", "#15263a"
            fg = ACCENT
        elif key in ["C", "⌫"]:
            base, light, dark = "#492d40", "#70445b", "#2c1a2b"
            fg = "#ff9fba"
        else:
            base, light, dark = "#252b3b", "#394256", "#151a27"
            fg = TEXT

        canvas = tk.Canvas(
            self.pad, bg=BG, highlightthickness=0,
            cursor="hand2", width=70, height=66
        )
        canvas.grid(row=row, column=col, columnspan=span,
                    sticky="nsew", padx=4, pady=4)
        state = {"hover": False, "down": False}

        def rounded(x1, y1, x2, y2, radius, color):
            points = [
                x1+radius,y1, x2-radius,y1, x2,y1,
                x2,y1+radius, x2,y2-radius, x2,y2,
                x2-radius,y2, x1+radius,y2, x1,y2,
                x1,y2-radius, x1,y1+radius, x1,y1
            ]
            canvas.create_polygon(points, smooth=True,
                                  fill=color, outline="")

        def draw(event=None):
            w, h = canvas.winfo_width(), canvas.winfo_height()
            if w < 20 or h < 20:
                return
            canvas.delete("all")
            offset = 4 if state["down"] else 0
            rounded(1, 5, w-1, h-1, 15, dark)
            rounded(1, 1+offset, w-1, h-6+offset, 15,
                    light if state["hover"] else base)
            if not state["down"]:
                canvas.create_line(
                    20, 3, w-20, 3, fill=light, width=2
                )
            canvas.create_text(
                w/2, (h-5)/2+offset, text=key, fill=fg,
                font=("Segoe UI", 19, "bold")
            )

        def enter(e):
            state["hover"] = True
            draw()

        def leave(e):
            state["hover"] = False
            state["down"] = False
            draw()

        def press(e):
            state["down"] = True
            draw()

        def release(e):
            was_down = state["down"]
            state["down"] = False
            draw()
            if was_down and 0 <= e.x < canvas.winfo_width() \
                    and 0 <= e.y < canvas.winfo_height():
                self.action(key)

        canvas.bind("<Configure>", draw)
        canvas.bind("<Enter>", enter)
        canvas.bind("<Leave>", leave)
        canvas.bind("<ButtonPress-1>", press)
        canvas.bind("<ButtonRelease-1>", release)

    def show(self, value):
        self.display.config(
            text=value[-20:],
            font=("Segoe UI", 34 if len(value) <= 12 else 23, "bold")
        )

    def action(self, key):
        if key == "C":
            self.expr = ""
            self.result = "0"
            self.finished = False
            self.history.config(text="READY")
            self.show("0")
            return

        if key == "⌫":
            self.expr = self.expr[:-1]
            self.finished = False
        elif key == "=":
            try:
                value = self.calculate(self.expr)
                self.history.config(text=self.expr + " =")
                self.result = self.format_number(value)
                self.expr = self.result
                self.finished = True
                self.show(self.result)
            except (ValueError, ZeroDivisionError, OverflowError):
                self.history.config(text="Calculation error")
                self.show("Error")
                self.expr = ""
                self.finished = True
            return
        elif key == "%":
            try:
                value = self.calculate(self.expr) / 100
                self.expr = self.format_number(value)
                self.finished = True
            except (ValueError, ZeroDivisionError, OverflowError):
                return
        else:
            key = {"÷": "/", "×": "*"}.get(key, key)
            if self.finished:
                if key not in "+-*/":
                    self.expr = ""
                self.finished = False
            if key in "+-*/" and self.expr and self.expr[-1] in "+-*/":
                self.expr = self.expr[:-1] + key
            else:
                self.expr += key

        self.show(self.expr or "0")
        self.history.config(text="CALCULATING")

    @staticmethod
    def calculate(expr):
        # Only numeric arithmetic is allowed.
        import ast
        import operator
        ops = {ast.Add: operator.add, ast.Sub: operator.sub,
               ast.Mult: operator.mul, ast.Div: operator.truediv}

        def visit(node):
            if isinstance(node, ast.Constant) and type(node.value) in (int, float):
                return node.value
            if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
                return -visit(node.operand)
            if isinstance(node, ast.BinOp) and type(node.op) in ops:
                return ops[type(node.op)](visit(node.left), visit(node.right))
            raise ValueError("Invalid expression")

        try:
            return visit(ast.parse(expr, mode="eval").body)
        except SyntaxError:
            raise ValueError("Invalid expression")

    @staticmethod
    def format_number(value):
        return f"{value:.12g}"

    def keyboard(self, event):
        mapping = {"Return": "=", "BackSpace": "⌫", "Escape": "C"}
        key = mapping.get(event.keysym, event.char)
        if key in "0123456789.+-*/%=" and key:
            self.action(key)
        elif key in ("⌫", "C"):
            self.action(key)


if __name__ == "__main__":
    root = tk.Tk()
    Calculator(root)
    root.mainloop()