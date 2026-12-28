
import tkinter as tk

# ==============================
# MAIN WINDOW
# ==============================

root = tk.Tk()
root.title("Advanced Password Strength Validator")
root.geometry("650x720")
root.configure(bg="#101827")
root.resizable(False, False)

BG = "#101827"
CARD = "#1E293B"
WHITE = "#FFFFFF"
BLUE = "#6366F1"
GREEN = "#22C55E"
RED = "#EF4444"
GREY = "#94A3B8"

# ==============================
# HEADING
# ==============================

heading = tk.Label(
    root,
    text="PASSWORD STRENGTH VALIDATOR",
    font=("Arial", 19, "bold"),
    bg=BG,
    fg="#818CF8"
)
heading.pack(pady=25)

# Heading animation
heading_colors = ["#818CF8", "#38BDF8", "#A78BFA"]
color_index = 0

def animate_heading():
    global color_index

    heading.config(fg=heading_colors[color_index])
    color_index = (color_index + 1) % len(heading_colors)

    root.after(600, animate_heading)

animate_heading()

# ==============================
# MAIN CARD
# ==============================

card = tk.Frame(root, bg=CARD, padx=30, pady=20)
card.pack(padx=30, pady=5, fill="both", expand=True)

tk.Label(
    card,
    text="Create a strong and secure password",
    font=("Arial", 11),
    bg=CARD,
    fg=GREY
).pack(pady=5)

# ==============================
# PASSWORD INPUT
# ==============================

tk.Label(
    card,
    text="Enter Your Password:",
    font=("Arial", 12, "bold"),
    bg=CARD,
    fg=WHITE
).pack(anchor="w", pady=(20, 8))

password_frame = tk.Frame(card, bg="#334155")
password_frame.pack(fill="x")

password_entry = tk.Entry(
    password_frame,
    font=("Arial", 15),
    show="*",
    bg="#334155",
    fg=WHITE,
    insertbackground=WHITE,
    relief="flat"
)
password_entry.pack(
    side="left",
    fill="x",
    expand=True,
    padx=12,
    pady=12
)

# Show / Hide password
def toggle_password():

    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        eye_button.config(text="HIDE")
    else:
        password_entry.config(show="*")
        eye_button.config(text="SHOW")


eye_button = tk.Button(
    password_frame,
    text="SHOW",
    command=toggle_password,
    bg="#334155",
    fg="#38BDF8",
    font=("Arial", 10, "bold"),
    relief="flat",
    cursor="hand2"
)
eye_button.pack(side="right", padx=10)

# ==============================
# PASSWORD CONDITIONS
# ==============================

conditions = [
    "Minimum 8 characters",
    "At least one uppercase letter",
    "At least one lowercase letter",
    "At least one digit",
    "At least one special character",
    "No spaces allowed"
]

tk.Label(
    card,
    text="PASSWORD REQUIREMENTS",
    font=("Arial", 11, "bold"),
    bg=CARD,
    fg=WHITE
).pack(anchor="w", pady=(20, 10))

condition_labels = []

for condition in conditions:

    label = tk.Label(
        card,
        text="○  " + condition,
        font=("Arial", 10),
        bg=CARD,
        fg=GREY
    )

    label.pack(anchor="w", pady=3)
    condition_labels.append(label)

# ==============================
# PROGRESS BAR
# ==============================

tk.Label(
    card,
    text="PASSWORD STRENGTH",
    font=("Arial", 11, "bold"),
    bg=CARD,
    fg=WHITE
).pack(anchor="w", pady=(18, 8))

progress_canvas = tk.Canvas(
    card,
    height=14,
    bg="#334155",
    highlightthickness=0
)
progress_canvas.pack(fill="x")

progress_bar = progress_canvas.create_rectangle(
    0, 0, 0, 14,
    fill=RED,
    outline=""
)

strength_label = tk.Label(
    card,
    text="Strength: Not Checked",
    font=("Arial", 12, "bold"),
    bg=CARD,
    fg=GREY
)
strength_label.pack(pady=12)

# ==============================
# ANIMATED PROGRESS BAR
# ==============================

animation_id = None

def animate_progress(target, color):

    global animation_id

    if animation_id is not None:
        root.after_cancel(animation_id)
        animation_id = None

    width = progress_canvas.winfo_width()
    current = 0

    def update_bar():

        nonlocal current
        global animation_id

        current = min(current + 3, target)

        progress_canvas.coords(
            progress_bar,
            0, 0,
            width * current / 100,
            14
        )

        progress_canvas.itemconfig(
            progress_bar,
            fill=color
        )

        if current < target:
            animation_id = root.after(15, update_bar)
        else:
            animation_id = None

    update_bar()

# ==============================
# PASSWORD VALIDATION
# ==============================

def validate_password():

    password = password_entry.get()

    if not password:

        strength_label.config(
            text="Please enter a password!",
            fg=RED
        )
        return

    # Check conditions
    results = [
        len(password) >= 8,
        any(ch.isupper() for ch in password),
        any(ch.islower() for ch in password),
        any(ch.isdigit() for ch in password),
        any(not ch.isalnum() and not ch.isspace()
            for ch in password),
        not any(ch.isspace() for ch in password)
    ]

    # Update conditions
    for i, passed in enumerate(results):

        if passed:
            condition_labels[i].config(
                text="✓  " + conditions[i],
                fg=GREEN
            )

        else:
            condition_labels[i].config(
                text="✗  " + conditions[i],
                fg=RED
            )

    # Calculate password strength
    score = sum(results)

    if score == 6:

        strength_label.config(
            text="Password Strength: STRONG",
            fg=GREEN
        )

        animate_progress(100, GREEN)

    else:

        strength_label.config(
            text="Password Strength: WEAK",
            fg=RED
        )

        percentage = (score / 6) * 100

        animate_progress(percentage, RED)

# ==============================
# LIVE CONDITION CHECKING
# ==============================

def live_check(event=None):

    password = password_entry.get()

    # Stop previous animation
    global animation_id

    if animation_id is not None:
        root.after_cancel(animation_id)
        animation_id = None

    # Reset progress bar
    progress_canvas.coords(
        progress_bar, 0, 0, 0, 14
    )

    strength_label.config(
        text="Click CHECK PASSWORD",
        fg=GREY
    )

    results = [
        len(password) >= 8,
        any(ch.isupper() for ch in password),
        any(ch.islower() for ch in password),
        any(ch.isdigit() for ch in password),
        any(not ch.isalnum() and not ch.isspace()
            for ch in password),
        not any(ch.isspace() for ch in password)
    ]

    for i, passed in enumerate(results):

        if passed:
            condition_labels[i].config(
                text="✓  " + conditions[i],
                fg=GREEN
            )

        else:
            condition_labels[i].config(
                text="○  " + conditions[i],
                fg=GREY
            )


password_entry.bind("<KeyRelease>", live_check)

# ==============================
# BUTTONS
# ==============================

button_frame = tk.Frame(card, bg=CARD)
button_frame.pack(pady=18)

check_button = tk.Button(
    button_frame,
    text="CHECK PASSWORD",
    command=validate_password,
    bg=BLUE,
    fg=WHITE,
    font=("Arial", 10, "bold"),
    width=18,
    pady=10,
    relief="flat",
    cursor="hand2"
)
check_button.pack(side="left", padx=7)

# ==============================
# NEW PASSWORD / CLEAR
# ==============================

def new_password():

    global animation_id

    if animation_id is not None:
        root.after_cancel(animation_id)
        animation_id = None

    password_entry.delete(0, tk.END)

    password_entry.config(show="*")
    eye_button.config(text="SHOW")

    for i, condition in enumerate(conditions):

        condition_labels[i].config(
            text="○  " + condition,
            fg=GREY
        )

    strength_label.config(
        text="Strength: Not Checked",
        fg=GREY
    )

    progress_canvas.coords(
        progress_bar, 0, 0, 0, 14
    )

    password_entry.focus()


new_button = tk.Button(
    button_frame,
    text="NEW PASSWORD",
    command=new_password,
    bg="#475569",
    fg=WHITE,
    font=("Arial", 10, "bold"),
    width=18,
    pady=10,
    relief="flat",
    cursor="hand2"
)
new_button.pack(side="left", padx=7)

# ==============================
# FOOTER
# ==============================

tk.Label(
    card,
    text="Stay Safe | Create Strong Passwords",
    font=("Arial", 9),
    bg=CARD,
    fg=GREY
).pack(pady=10)

password_entry.focus()

# ==============================
# RUN APPLICATION
# ==============================

root.mainloop()
