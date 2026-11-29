import tkinter as tk
from tkinter import ttk
import time

BG = "#101319"
PANEL = "#191f2a"
PANEL2 = "#222b39"
ACCENT = "#35d6d0"
TEXT = "#f2f5f8"
MUTED = "#9aa8b8"

class BedWarsX:
    def __init__(self, root):
        self.root = root
        self.root.title("BedWars X")
        self.root.geometry("900x580")
        self.root.minsize(780, 500)
        self.root.configure(bg=BG)
        self.clicks = 0
        self.last_click = time.time()
        self.cps = 0
        self.show_keystrokes = tk.BooleanVar(value=True)
        self.show_cps = tk.BooleanVar(value=True)
        self.show_clock = tk.BooleanVar(value=True)
        self._build()
        self._tick()

    def _build(self):
        sidebar = tk.Frame(self.root, bg="#0c1016", width=205)
        sidebar.pack(side="left", fill="y")
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="BEDWARS", bg="#0c1016", fg=TEXT,
                 font=("Segoe UI", 21, "bold")).pack(anchor="w", padx=22, pady=(28, 0))
        tk.Label(sidebar, text="X  /  COMPANION", bg="#0c1016", fg=ACCENT,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=23, pady=(0, 35))

        for name in ("OVERVIEW", "HUD WIDGETS", "SETTINGS", "ABOUT"):
            tk.Label(sidebar, text=name, bg="#0c1016", fg=MUTED,
                     font=("Segoe UI", 9, "bold")).pack(anchor="w", padx=24, pady=12)

        main = tk.Frame(self.root, bg=BG)
        main.pack(side="left", fill="both", expand=True, padx=30, pady=27)

        top = tk.Frame(main, bg=BG)
        top.pack(fill="x")
        tk.Label(top, text="Dashboard", bg=BG, fg=TEXT,
                 font=("Segoe UI", 25, "bold")).pack(side="left")
        tk.Label(top, text="MINECRAFT 1.8.9 COMPANION", bg=BG, fg=ACCENT,
                 font=("Segoe UI", 9, "bold")).pack(side="right", pady=13)

        tk.Label(main, text="Seu painel auxiliar para BedWars.",
                 bg=BG, fg=MUTED, font=("Segoe UI", 11)).pack(anchor="w", pady=(5, 22))

        cards = tk.Frame(main, bg=BG)
        cards.pack(fill="x")
        self._card(cards, "CLICKS POR SEGUNDO", "0", "CPS", 0)
        self._card(cards, "STATUS", "PRONTO", "Companion local", 1)
        self._card(cards, "VERSÃO", "1.8.9", "Minecraft Java", 2)

        box = tk.Frame(main, bg=PANEL, highlightthickness=1, highlightbackground="#293342")
        box.pack(fill="both", expand=True, pady=(22, 0))
        tk.Label(box, text="HUD WIDGETS", bg=PANEL, fg=TEXT,
                 font=("Segoe UI", 14, "bold")).pack(anchor="w", padx=22, pady=(20, 5))
        tk.Label(box, text="Ative os elementos que deseja acompanhar neste painel.",
                 bg=PANEL, fg=MUTED, font=("Segoe UI", 10)).pack(anchor="w", padx=22, pady=(0, 15))

        self._check(box, "Contador CPS (clique no botão abaixo)", self.show_cps)
        self._check(box, "Keystrokes demonstrativos (W A S D)", self.show_keystrokes)
        self._check(box, "Relógio", self.show_clock)

        actions = tk.Frame(box, bg=PANEL)
        actions.pack(fill="x", padx=22, pady=17)
        tk.Button(actions, text="REGISTRAR CLIQUE", command=self._click,
                  bg=ACCENT, fg="#071316", activebackground="#7ce9e4",
                  relief="flat", font=("Segoe UI", 9, "bold"), padx=18, pady=10,
                  cursor="hand2").pack(side="left")
        self.clock_label = tk.Label(actions, text="", bg=PANEL, fg=MUTED,
                                    font=("Segoe UI", 10))
        self.clock_label.pack(side="right")

        footer = tk.Label(main,
            text="Ferramenta independente: não injeta código no Minecraft nem altera partidas.",
            bg=BG, fg="#718094", font=("Segoe UI", 8))
        footer.pack(anchor="w", pady=(13, 0))

    def _card(self, parent, title, value, sub, col):
        card = tk.Frame(parent, bg=PANEL, padx=17, pady=16,
                        highlightthickness=1, highlightbackground="#293342")
        card.grid(row=0, column=col, sticky="nsew", padx=(0 if col == 0 else 10, 0))
        parent.grid_columnconfigure(col, weight=1)
        tk.Label(card, text=title, bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        value_label = tk.Label(card, text=value, bg=PANEL, fg=ACCENT if col == 0 else TEXT,
                               font=("Segoe UI", 20, "bold"))
        value_label.pack(anchor="w", pady=(9, 0))
        tk.Label(card, text=sub, bg=PANEL, fg=MUTED,
                 font=("Segoe UI", 9)).pack(anchor="w", pady=(2, 0))
        if col == 0:
            self.cps_label = value_label

    def _check(self, parent, label, variable):
        tk.Checkbutton(parent, text=label, variable=variable, bg=PANEL, fg=TEXT,
                       activebackground=PANEL, activeforeground=TEXT,
                       selectcolor=PANEL2, font=("Segoe UI", 10),
                       relief="flat").pack(anchor="w", padx=22, pady=5)

    def _click(self):
        now = time.time()
        if now - self.last_click > 1:
            self.clicks = 0
        self.clicks += 1
        self.last_click = now
        self.cps = self.clicks
        self.cps_label.config(text=str(self.cps) if self.show_cps.get() else "OFF")

    def _tick(self):
        if time.time() - self.last_click > 1:
            self.clicks = 0
            self.cps = 0
        self.cps_label.config(text=str(self.cps) if self.show_cps.get() else "OFF")
        self.clock_label.config(text=time.strftime("%H:%M:%S") if self.show_clock.get() else "")
        self.root.after(200, self._tick)

if __name__ == "__main__":
    root = tk.Tk()
    app = BedWarsX(root)
    root.mainloop()
