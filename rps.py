import tkinter as tk, random, json, os
from tkinter import messagebox

class RPS:
    def __init__(self, root):
        self.root, self.file, self.active = root, "rps_score.json", True
        self.d = {"user": 0, "cpu": 0, "round": 0}
        if os.path.exists(self.file):
            with open(self.file, "r") as f: self.d.update(json.load(f))

        self.opt = {"Rock": "✊", "Paper": "✋", "Scissors": "✌"}
        self.win = {"Rock": "Scissors", "Paper": "Rock", "Scissors": "Paper"}

        tk.Label(root, text="BEST OF 3: CPU SPINS UNTIL YOU CLICK", bg="#ffffd0").pack(fill='x')
        self.lr = tk.Label(root, text=f"ROUND: {self.d['round']}/3")
        self.lr.pack()
        self.ls = tk.Label(root, text=f"{self.d['user']} - {self.d['cpu']}", font=("Arial", 20, "bold"))
        self.ls.pack()

        # Canvas creates a fixed-size "window" so emojis don't push the UI
        self.canv = tk.Canvas(root, width=400, height=100, highlightthickness=0)
        self.canv.pack()
        self.txt = self.canv.create_text(200, 50, text="", font=("Arial", 50))

        f = tk.Frame(root)
        f.pack(pady=10)
        for c in self.opt:
            tk.Button(f, text=f"{self.opt[c]} {c}", width=8, command=lambda x=c: self.play(x)).pack(side=tk.LEFT, padx=2)
        self.spin()

    def spin(self):
        if self.active:
            self.cpu = random.choice(list(self.opt.keys()))
            self.canv.itemconfig(self.txt, text=f"👤 VS {self.opt[self.cpu]}")
            self.root.after(80, self.spin)

    def play(self, u):
        if not self.active: return
        self.active, self.d["round"] = False, self.d["round"] + 1
        res = "DRAW" if u == self.cpu else ("WIN" if self.win[u] == self.cpu else "LOSS")
        if res == "WIN": self.d["user"] += 1
        elif res == "LOSS": self.d["cpu"] += 1

        self.canv.itemconfig(self.txt, text=f"{self.opt[u]} VS {self.opt[self.cpu]}")
        self.ls.config(text=f"{self.d['user']} - {self.d['cpu']}")
        self.lr.config(text=f"ROUND: {self.d['round']}/3")
        with open(self.file, "w") as f: json.dump(self.d, f)
        
        if self.d["round"] >= 3: self.root.after(1000, self.end)
        else: self.root.after(1000, self.reset)

    def reset(self):
        self.active = True
        self.spin()

    def end(self):
        u, c = self.d["user"], self.d["cpu"]
        m = "WINNER!" if u > c else ("LOSER!" if u < c else "DRAW!")
        if messagebox.askyesno("Done", f"{m}\nPlay again?"):
            self.d = {"user": 0, "cpu": 0, "round": 0}
            self.ls.config(text="0 - 0")
            self.reset()
        else: self.root.destroy()

root = tk.Tk()
RPS(root).root.mainloop()