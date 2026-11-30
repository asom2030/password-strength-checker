import tkinter as tk

def analyze_password():
    password = entry.get()
    score = 0
    recommendations = []

    common_patterns = [
        "12345", "password", "qwerty",
        "admin", "111111", "abc123", "welcome"
    ]

    if len(password) >= 12:
        score += 1
    else:
        recommendations.append("Use at least 12 characters.")

    if any(c.isupper() for c in password):
        score += 1
    else:
        recommendations.append("Add uppercase letters.")

    if any(c.islower() for c in password):
        score += 1
    else:
        recommendations.append("Add lowercase letters.")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        recommendations.append("Add numbers.")

    if any(not c.isalnum() and not c.isspace() for c in password):
        score += 1
    else:
        recommendations.append("Add special characters.")

    if any(p in password.lower() for p in common_patterns):
        score = min(score, 2)
        recommendations.append("Avoid common words and patterns.")

    if len(password) < 8 or score <= 2:
        strength = "Weak"
        color = "#ef4444"
    elif score <= 4:
        strength = "Medium"
        color = "#fbbf24"
    else:
        strength = "Strong"
        color = "#22c55e"

    result.config(text=strength + " Password", fg=color)
    score_label.config(text=f"Security Score: {score} / 5")

    for i in range(5):
        bars[i].config(bg=color if i < score else "#334155")

    if recommendations:
        advice.config(text="\n".join("- " + r for r in recommendations))
    else:
        advice.config(text="All basic security checks passed.")

def toggle_password():
    if entry.cget("show") == "*":
        entry.config(show="")
        show_button.config(text="Hide")
    else:
        entry.config(show="*")
        show_button.config(text="Show")

def clear_password():
    entry.delete(0, tk.END)
    result.config(text="Not analyzed", fg="white")
    score_label.config(text="Security Score: - / 5")
    advice.config(text="Recommendations will appear here.")
    for bar in bars:
        bar.config(bg="#334155")

root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("540x650")
root.configure(bg="#0f172a")

tk.Label(
    root, text="Password Strength Checker",
    font=("Arial", 20, "bold"),
    bg="#0f172a", fg="#38bdf8"
).pack(pady=(25, 5))

tk.Label(
    root, text="Cybersecurity Portfolio | Project 01",
    bg="#0f172a", fg="#94a3b8"
).pack(pady=5)

tk.Label(
    root, text="Enter a test password",
    bg="#0f172a", fg="white"
).pack(pady=(20, 5))

entry = tk.Entry(
    root, font=("Arial", 16),
    width=28, show="*"
)
entry.pack(pady=5)

show_button = tk.Button(
    root, text="Show",
    command=toggle_password
)
show_button.pack(pady=5)

tk.Button(
    root, text="Analyze Password",
    command=analyze_password,
    bg="#0284c7", fg="white",
    font=("Arial", 12, "bold"),
    width=25
).pack(pady=15)

result = tk.Label(
    root, text="Not analyzed",
    font=("Arial", 18, "bold"),
    bg="#0f172a", fg="white"
)
result.pack(pady=5)

bar_frame = tk.Frame(root, bg="#0f172a")
bar_frame.pack(pady=10)

bars = []

for i in range(5):
    bar = tk.Frame(
        bar_frame, bg="#334155",
        width=75, height=12
    )
    bar.pack(side="left", padx=3)
    bars.append(bar)

score_label = tk.Label(
    root, text="Security Score: - / 5",
    bg="#0f172a", fg="white",
    font=("Arial", 12)
)
score_label.pack(pady=5)

tk.Label(
    root, text="Security Recommendations",
    font=("Arial", 13, "bold"),
    bg="#0f172a", fg="#38bdf8"
).pack(pady=(15, 5))

advice = tk.Label(
    root, text="Recommendations will appear here.",
    bg="#1e293b", fg="white",
    font=("Arial", 11),
    wraplength=450, justify="left",
    padx=15, pady=10
)
advice.pack(padx=20, fill="x")

tk.Button(
    root, text="Clear",
    command=clear_password,
    width=20
).pack(pady=15)

tk.Label(
    root, text="Educational Password Security Tool",
    bg="#0f172a", fg="#94a3b8"
).pack(pady=5)

root.mainloop()