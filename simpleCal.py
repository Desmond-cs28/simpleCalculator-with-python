import tkinter as tk
from tkinter import font
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("CALC")
        self.root.geometry("420x700")
        self.root.resizable(False, False)
        self.root.configure(bg="#0a0a0a")

        self.expression = ""
        self.display_var = tk.StringVar(value="0")
        self.sub_display_var = tk.StringVar(value="")
        self.just_evaluated = False

        self._build_ui()
        self.root.bind("<Key>", self.key_press)

    def _build_ui(self):
        BG = "#0a0a0a"
        DISPLAY_BG = "#111111"
        GOLD = "#c9a84c"
        GOLD_DARK = "#a07830"
        WHITE = "#f5f5f5"
        MUTED = "#888888"
        BTN_BG = "#1a1a1a"
        BTN_HOVER = "#252525"
        OPERATOR_BG = "#1f1a0e"
        OPERATOR_HOVER = "#2e250f"
        EQUALS_BG = GOLD
        EQUALS_HOVER = "#dbb85a"
        FUNC_BG = "#141414"
        FUNC_HOVER = "#1e1e1e"

        display_frame = tk.Frame(self.root, bg=DISPLAY_BG, padx=28, pady=24)
        display_frame.pack(fill="x")

        title_label = tk.Label(
            display_frame, text="CALC", bg=DISPLAY_BG,
            fg=GOLD, font=("Georgia", 11, "bold"), anchor="w"
        )
        title_label.pack(fill="x")

        self.sub_label = tk.Label(
            display_frame, textvariable=self.sub_display_var,
            bg=DISPLAY_BG, fg=MUTED,
            font=("Courier New", 14), anchor="e", height=1
        )
        self.sub_label.pack(fill="x", pady=(10, 0))

        self.main_label = tk.Label(
            display_frame, textvariable=self.display_var,
            bg=DISPLAY_BG, fg=WHITE,
            font=("Georgia", 48, "bold"), anchor="e"
        )
        self.main_label.pack(fill="x")

        sep = tk.Frame(self.root, bg=GOLD, height=1)
        sep.pack(fill="x")

        btn_frame = tk.Frame(self.root, bg=BG, padx=16, pady=16)
        btn_frame.pack(fill="both", expand=True)

        buttons = [
            [("AC", "func"), ("±", "func"), ("%", "func"), ("÷", "op")],
            [("7", "num"),   ("8", "num"),  ("9", "num"),  ("×", "op")],
            [("4", "num"),   ("5", "num"),  ("6", "num"),  ("−", "op")],
            [("1", "num"),   ("2", "num"),  ("3", "num"),  ("+", "op")],
            [(".", "num"),   ("0", "num"),  ("⌫", "func"), ("=", "eq")],
        ]

        for r, row in enumerate(buttons):
            btn_frame.rowconfigure(r, weight=1, minsize=88)
            for c, (label, kind) in enumerate(row):
                btn_frame.columnconfigure(c, weight=1, minsize=88)

                if kind == "num":
                    bg, fg, hov = BTN_BG, WHITE, BTN_HOVER
                    font_style = ("Georgia", 22)
                elif kind == "op":
                    bg, fg, hov = OPERATOR_BG, GOLD, OPERATOR_HOVER
                    font_style = ("Georgia", 24, "bold")
                elif kind == "eq":
                    bg, fg, hov = EQUALS_BG, "#0a0a0a", EQUALS_HOVER
                    font_style = ("Georgia", 26, "bold")
                else:
                    bg, fg, hov = FUNC_BG, MUTED, FUNC_HOVER
                    font_style = ("Georgia", 18)

                btn = tk.Label(
                    btn_frame, text=label, bg=bg, fg=fg,
                    font=font_style, cursor="hand2",
                    relief="flat"
                )
                btn.grid(row=r, column=c, sticky="nsew", padx=5, pady=5)

                btn.bind("<Enter>", lambda e, b=btn, h=hov: b.config(bg=h))
                btn.bind("<Leave>", lambda e, b=btn, orig=bg: b.config(bg=orig))
                btn.bind("<Button-1>", lambda e, l=label: self.on_click(l))
                btn.bind("<ButtonRelease-1>", lambda e, b=btn, orig=bg: b.config(bg=orig))

        self.root.after(100, self._add_roundness_effect)

    def _add_roundness_effect(self):
        pass

    def on_click(self, label):
        if label == "AC":
            self.expression = ""
            self.display_var.set("0")
            self.sub_display_var.set("")
            self.just_evaluated = False

        elif label == "⌫":
            if self.just_evaluated:
                self.expression = ""
                self.display_var.set("0")
                self.just_evaluated = False
            elif self.expression:
                self.expression = self.expression[:-1]
                self.display_var.set(self.expression if self.expression else "0")

        elif label == "=":
            self._evaluate()

        elif label == "±":
            if self.just_evaluated:
                val = self.display_var.get()
                if val.startswith("-"):
                    val = val[1:]
                else:
                    val = "-" + val
                self.expression = val
                self.display_var.set(val)
            elif self.expression:
                if self.expression.startswith("-"):
                    self.expression = self.expression[1:]
                else:
                    self.expression = "-" + self.expression
                self.display_var.set(self.expression)

        elif label == "%":
            try:
                val = float(self.expression)
                result = val / 100
                self.sub_display_var.set(self.expression + "%")
                self.expression = self._format_result(result)
                self.display_var.set(self.expression)
                self.just_evaluated = True
            except:
                self.display_var.set("Error")

        else:
            sym_map = {"÷": "/", "×": "*", "−": "-"}
            actual = sym_map.get(label, label)

            if self.just_evaluated and label in sym_map or label == "+":
                self.just_evaluated = False
            elif self.just_evaluated:
                self.expression = ""
                self.just_evaluated = False

            self.expression += actual

            display_expr = self.expression
            for k, v in {"/": "÷", "*": "×", "-": "−"}.items():
                display_expr = display_expr.replace(k, v)
            self.display_var.set(display_expr[-20:])

    def _evaluate(self):
        try:
            self.sub_display_var.set(
                self.expression.replace("/", "÷").replace("*", "×").replace("-", "−") + " ="
            )
            result = eval(self.expression)
            formatted = self._format_result(result)
            self.expression = formatted
            self.display_var.set(formatted)
            self.just_evaluated = True
        except ZeroDivisionError:
            self.display_var.set("∞")
            self.expression = ""
            self.just_evaluated = False
        except:
            self.display_var.set("Error")
            self.expression = ""
            self.just_evaluated = False

    def _format_result(self, result):
        if isinstance(result, float) and result.is_integer():
            return str(int(result))
        return f"{result:.10g}"

    def key_press(self, event):
        key_map = {
            "Return": "=", "BackSpace": "⌫", "Escape": "AC",
            "/": "÷", "*": "×", "-": "−",
            "0": "0", "1": "1", "2": "2", "3": "3", "4": "4",
            "5": "5", "6": "6", "7": "7", "8": "8", "9": "9",
            ".": ".", "+": "+", "equal": "=", "percent": "%"
        }
        mapped = key_map.get(event.keysym) or key_map.get(event.char)
        if mapped:
            self.on_click(mapped)


if __name__ == "__main__":
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()