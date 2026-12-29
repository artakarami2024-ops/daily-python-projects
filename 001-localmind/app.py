"""LocalMind: offline passage search."""
import re
import math
from collections import Counter
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog

def tokens(text):
    return re.findall(r"[^\W_]+", text.casefold(), re.UNICODE)

def rank(query, passages):
    q = set(tokens(query))
    counts = [Counter(tokens(p[1])) for p in passages]
    n = len(counts)
    weights = {t: math.log(1 + (n + 1)/(1 + sum(t in c for c in counts))) for t in q}
    scored = []
    for (name, body), c in zip(passages, counts):
        score = sum(weights[t] * (1 + math.log(c[t])) for t in q if c[t]) / math.sqrt(max(1, sum(c.values())))
        if score:
            scored.append((score, name, body))
    return sorted(scored, key=lambda x: -x[0])

def load(paths):
    passages = []
    for path in paths:
        p = Path(path)
        if p.stat().st_size > 5_000_000:
            raise ValueError(f"File too large: {p.name}")
        words = p.read_text(encoding="utf-8-sig").split()
        for i in range(0, len(words), 120):
            passages.append((f"{p.name} · passage {i//120+1}", " ".join(words[i:i+120])))
    return passages

def main():
    root = tk.Tk()
    root.title("LocalMind | Offline search")
    root.geometry("850x600")
    root.configure(bg="#101827")
    data = []
    status = tk.StringVar(value="Select UTF-8 text or Markdown files")
    tk.Label(root, text="LocalMind", font=("Arial", 30, "bold"), bg="#101827", fg="#67e8f9").pack(pady=18)
    def choose():
        paths = filedialog.askopenfilenames(filetypes=[("Text documents", "*.txt *.md")])
        if not paths:
            return
        try:
            data[:] = load(paths)
            status.set(f"{len(data)} passages indexed locally")
        except (OSError, UnicodeError, ValueError) as e:
            status.set(str(e))
    ttk.Button(root, text="Add documents", command=choose).pack()
    tk.Label(root, textvariable=status, bg="#101827", fg="white").pack(pady=8)
    query = ttk.Entry(root, font=("Arial", 15))
    query.pack(fill="x", padx=25, pady=10)
    output = tk.Text(root, bg="#182437", fg="#e2e8f0", wrap="word", padx=15, pady=15)
    def search(event=None):
        output.delete("1.0", "end")
        hits = rank(query.get(), data)[:8]
        for score, name, body in hits:
            output.insert("end", f"{name}  |  {score:.2f}\n{body}\n\n")
        if not hits:
            output.insert("end", "No matching passages.")
    ttk.Button(root, text="Search", command=search).pack(pady=5)
    query.bind("<Return>", search)
    output.pack(fill="both", expand=True, padx=25, pady=15)
    root.mainloop()

if __name__ == "__main__":
    main()
