import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import matplotlib.animation as animation
import threading
import time
import math

# Try to import pygame for music, fallback gracefully
try:
    import pygame
    PYGAME_AVAILABLE = True
except ImportError:
    PYGAME_AVAILABLE = False

# COLOUR PALETTE
BG        = "#1a1a2e"
PANEL     = "#16213e"
ACCENT    = "#e94560"
TEXT      = "#eaeaea"
ENTRY_BG  = "#0f3460"
BTN_BG    = "#e94560"
BTN_FG    = "#ffffff"
GRID_CLR  = "#2a2a4a"

FONT_H1   = ("Segoe UI", 18, "bold")
FONT_H2   = ("Segoe UI", 13, "bold")
FONT_BODY = ("Segoe UI", 11)
FONT_SM   = ("Segoe UI", 9)

# HELPER – styled button

def mk_btn(parent, text, cmd, **kw):
    # Allow callers to override bg/fg/activebackground via kw
    bg  = kw.pop("bg", BTN_BG)
    fg  = kw.pop("fg", BTN_FG)
    abg = kw.pop("activebackground", "#c73652")
    b = tk.Button(parent, text=text, command=cmd,
                  bg=bg, fg=fg,
                  font=FONT_BODY, relief="flat",
                  activebackground=abg, activeforeground=fg,
                  padx=14, pady=6, cursor="hand2", **kw)
    return b

def mk_entry(parent, **kw):
    e = tk.Entry(parent, bg=ENTRY_BG, fg=TEXT, insertbackground=TEXT,
                 font=FONT_BODY, relief="flat", **kw)
    return e

# FAKE in-memory user store (replaces Azure for demo)
_USERS = {}   # { username: password }

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Dai Lam Hoang - LAB University of Applied Sciences")
        self.configure(bg=BG)
        self.geometry("1100x720")
        self.resizable(True, True)

        self.current_user = None

        # Container that holds all frames
        container = tk.Frame(self, bg=BG)
        container.pack(fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        for F in (LoginView, MainMenuView, MatrixView,
                  RotateSquareView, RotateCubeView, RocketView):
            frame = F(container, self)
            self.frames[F.__name__] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show("LoginView")

    def show(self, name):
        frame = self.frames[name]
        frame.tkraise()
        if hasattr(frame, "on_show"):
            frame.on_show()

# 1. LOGIN / REGISTER VIEW
class LoginView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG)
        self.controller = controller

        tk.Label(self, text="Dai Lam App", font=("Segoe UI", 28, "bold"),
                 bg=BG, fg=ACCENT).pack(pady=(60, 4))
        tk.Label(self, text="LAB University of Applied Sciences",
                 font=FONT_SM, bg=BG, fg="#888").pack(pady=(0, 40))

        form = tk.Frame(self, bg=PANEL, padx=40, pady=40)
        form.pack()

        self._tab = tk.StringVar(value="login")

        tabs = tk.Frame(form, bg=PANEL)
        tabs.pack(fill="x", pady=(0, 20))
        self._login_tab = tk.Button(tabs, text="Login", font=FONT_H2,
                                    bg=ACCENT, fg=BTN_FG, relief="flat",
                                    padx=20, pady=6, cursor="hand2",
                                    command=self._show_login)
        self._login_tab.pack(side="left", padx=(0, 4))
        self._reg_tab = tk.Button(tabs, text="Register", font=FONT_H2,
                                  bg=ENTRY_BG, fg=TEXT, relief="flat",
                                  padx=20, pady=6, cursor="hand2",
                                  command=self._show_register)
        self._reg_tab.pack(side="left")

        # Login widgets
        self._login_frame = tk.Frame(form, bg=PANEL)
        tk.Label(self._login_frame, text="Username", bg=PANEL, fg=TEXT,
                 font=FONT_BODY).pack(anchor="w")
        self.login_user = mk_entry(self._login_frame, width=28)
        self.login_user.pack(pady=(2, 10), ipady=5)
        tk.Label(self._login_frame, text="Password", bg=PANEL, fg=TEXT,
                 font=FONT_BODY).pack(anchor="w")
        self.login_pass = mk_entry(self._login_frame, width=28, show="•")
        self.login_pass.pack(pady=(2, 16), ipady=5)
        mk_btn(self._login_frame, "Login", self._do_login).pack(fill="x")

        # Register widgets
        self._reg_frame = tk.Frame(form, bg=PANEL)
        tk.Label(self._reg_frame, text="Username", bg=PANEL, fg=TEXT,
                 font=FONT_BODY).pack(anchor="w")
        self.reg_user = mk_entry(self._reg_frame, width=28)
        self.reg_user.pack(pady=(2, 10), ipady=5)
        tk.Label(self._reg_frame, text="Password", bg=PANEL, fg=TEXT,
                 font=FONT_BODY).pack(anchor="w")
        self.reg_pass = mk_entry(self._reg_frame, width=28, show="•")
        self.reg_pass.pack(pady=(2, 10), ipady=5)
        tk.Label(self._reg_frame, text="Confirm Password", bg=PANEL, fg=TEXT,
                 font=FONT_BODY).pack(anchor="w")
        self.reg_conf = mk_entry(self._reg_frame, width=28, show="•")
        self.reg_conf.pack(pady=(2, 16), ipady=5)
        mk_btn(self._reg_frame, "Register", self._do_register).pack(fill="x")

        self._show_login()

    def _show_login(self):
        self._reg_frame.pack_forget()
        self._login_frame.pack()
        self._login_tab.config(bg=ACCENT)
        self._reg_tab.config(bg=ENTRY_BG)

    def _show_register(self):
        self._login_frame.pack_forget()
        self._reg_frame.pack()
        self._reg_tab.config(bg=ACCENT)
        self._login_tab.config(bg=ENTRY_BG)

    def _do_login(self):
        u = self.login_user.get().strip()
        p = self.login_pass.get()
        if u in _USERS and _USERS[u] == p:
            self.controller.current_user = u
            self.controller.show("MainMenuView")
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")

    def _do_register(self):
        u = self.reg_user.get().strip()
        p = self.reg_pass.get()
        c = self.reg_conf.get()
        if not u:
            messagebox.showerror("Error", "Username cannot be empty.")
            return
        if p != c:
            messagebox.showerror("Error", "Passwords do not match.")
            return
        if u in _USERS:
            messagebox.showerror("Error", "Username already taken.")
            return
        _USERS[u] = p
        messagebox.showinfo("Success", f"Account '{u}' created! You can now login.")
        self._show_login()

# 2. MAIN MENU
class MainMenuView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG)
        self.controller = controller

        tk.Label(self, text="NumPy App", font=("Segoe UI", 24, "bold"),
                 bg=BG, fg=ACCENT).pack(pady=(40, 4))
        self.user_lbl = tk.Label(self, text="", font=FONT_BODY, bg=BG, fg="#aaa")
        self.user_lbl.pack(pady=(0, 30))

        btn_data = [
            ("Matrix Calculator",  "MatrixView"),
            ("Rotate Square (3D)", "RotateSquareView"),
            ("Rotate Cube (3D)",   "RotateCubeView"),
            ("Rockets to the Moon","RocketView"),
        ]
        for label, view in btn_data:
            mk_btn(self, label, lambda v=view: controller.show(v),
                   width=28).pack(pady=6)

        mk_btn(self, "Logout", self._logout,
               bg=ENTRY_BG).pack(pady=(30, 0))

    def on_show(self):
        self.user_lbl.config(
            text=f"Logged in as: {self.controller.current_user}")

    def _logout(self):
        self.controller.current_user = None
        self.controller.show("LoginView")

# 3. MATRIX CALCULATOR
class MatrixView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG)
        self.controller = controller

        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=20, pady=10)
        tk.Button(header, text="← Back", command=lambda: controller.show("MainMenuView"),
                  bg=ENTRY_BG, fg=TEXT, font=FONT_SM, relief="flat",
                  cursor="hand2").pack(side="left")
        tk.Label(header, text="Matrix Calculator", font=FONT_H1,
                 bg=BG, fg=ACCENT).pack(side="left", padx=20)

        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=30, pady=10)

        # Left: Matrix A
        self._ma_frame = self._matrix_panel(body, "Matrix A")
        self._ma_frame.pack(side="left", padx=10)

        # Centre: operation + result
        mid = tk.Frame(body, bg=BG)
        mid.pack(side="left", padx=20, fill="y")

        tk.Label(mid, text="Operation", bg=BG, fg=TEXT, font=FONT_BODY).pack(pady=(20, 4))
        self.op = tk.StringVar(value="add")
        for txt, val in [("Addition (+)", "add"), ("Subtraction (-)", "sub"),
                         ("Multiplication (x)", "mul")]:
            tk.Radiobutton(mid, text=txt, variable=self.op, value=val,
                           bg=BG, fg=TEXT, selectcolor=ACCENT,
                           activebackground=BG, font=FONT_BODY).pack(anchor="w")

        mk_btn(mid, "Calculate", self._calculate).pack(pady=16)

        tk.Label(mid, text="Result", bg=BG, fg=TEXT, font=FONT_H2).pack(pady=(10, 4))
        self.result_lbl = tk.Label(mid, text="—", bg=PANEL, fg=TEXT,
                                   font=("Courier New", 12), justify="left",
                                   padx=12, pady=10, width=22)
        self.result_lbl.pack()

        # Right: Matrix B
        self._mb_frame = self._matrix_panel(body, "Matrix B")
        self._mb_frame.pack(side="left", padx=10)

    def _matrix_panel(self, parent, title):
        frame = tk.Frame(parent, bg=PANEL, padx=14, pady=14)
        tk.Label(frame, text=title, bg=PANEL, fg=ACCENT,
                 font=FONT_H2).grid(row=0, column=0, columnspan=3, pady=(0, 8))
        entries = []
        for r in range(3):
            row_e = []
            for c in range(3):
                e = mk_entry(frame, width=5)
                e.insert(0, "0")
                e.grid(row=r+1, column=c, padx=3, pady=3, ipady=4)
                row_e.append(e)
            entries.append(row_e)
        frame.entries = entries
        return frame

    def _read_matrix(self, frame):
        data = []
        for row in frame.entries:
            r = []
            for e in row:
                try:
                    r.append(float(e.get()))
                except ValueError:
                    r.append(0.0)
            data.append(r)
        return np.array(data)

    def _calculate(self):
        A = self._read_matrix(self._ma_frame)
        B = self._read_matrix(self._mb_frame)
        op = self.op.get()
        try:
            if op == "add":
                R = np.add(A, B)
            elif op == "sub":
                R = np.subtract(A, B)
            else:
                R = np.matmul(A, B)
            lines = []
            for row in R:
                lines.append("  ".join(f"{v:7.2f}" for v in row))
            self.result_lbl.config(text="\n".join(lines))
        except Exception as ex:
            messagebox.showerror("Error", str(ex))

# 4. ROTATE SQUARE IN 3D
class RotateSquareView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG)
        self.controller = controller

        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=20, pady=10)
        tk.Button(header, text="← Back",
                  command=lambda: controller.show("MainMenuView"),
                  bg=ENTRY_BG, fg=TEXT, font=FONT_SM, relief="flat",
                  cursor="hand2").pack(side="left")
        tk.Label(header, text="Rotate Square (3D)", font=FONT_H1,
                 bg=BG, fg=ACCENT).pack(side="left", padx=20)

        # Matplotlib figure
        self.fig = plt.Figure(figsize=(5.5, 4.5), facecolor=BG)
        self.ax = self.fig.add_subplot(111, projection='3d')
        self._style_ax()

        canvas = FigureCanvasTkAgg(self.fig, master=self)
        canvas.get_tk_widget().pack(pady=5)
        self.canvas = canvas

        # Sliders
        ctrl = tk.Frame(self, bg=BG)
        ctrl.pack(pady=6)
        self.rx = self._slider(ctrl, "X°", 0)
        self.ry = self._slider(ctrl, "Y°", 1)
        self.rz = self._slider(ctrl, "Z°", 2)

        self._draw()

    def _slider(self, parent, label, col):
        tk.Label(parent, text=label, bg=BG, fg=TEXT,
                 font=FONT_BODY).grid(row=0, column=col*2, padx=(10, 2))
        s = tk.Scale(parent, from_=0, to=360, orient="horizontal",
                     bg=BG, fg=TEXT, troughcolor=ENTRY_BG,
                     highlightthickness=0, length=160,
                     command=lambda _: self._draw())
        s.grid(row=0, column=col*2+1, padx=(0, 10))
        return s

    def _style_ax(self):
        self.ax.set_facecolor(BG)
        self.fig.patch.set_facecolor(BG)
        for pane in [self.ax.xaxis.pane, self.ax.yaxis.pane, self.ax.zaxis.pane]:
            pane.fill = False
        self.ax.tick_params(colors=TEXT, labelsize=7)
        for spine in self.ax.spines.values():
            spine.set_color(GRID_CLR)

    def _rotation_matrix(self, rx, ry, rz):
        rx, ry, rz = np.radians([rx, ry, rz])
        Rx = np.array([[1, 0, 0],
                       [0, np.cos(rx), -np.sin(rx)],
                       [0, np.sin(rx),  np.cos(rx)]])
        Ry = np.array([[ np.cos(ry), 0, np.sin(ry)],
                       [0, 1, 0],
                       [-np.sin(ry), 0, np.cos(ry)]])
        Rz = np.array([[np.cos(rz), -np.sin(rz), 0],
                       [np.sin(rz),  np.cos(rz), 0],
                       [0, 0, 1]])
        return Rz @ Ry @ Rx

    def _draw(self):
        self.ax.cla()
        self._style_ax()

        square = np.array([[-1, -1, 0], [1, -1, 0],
                            [1,  1, 0], [-1,  1, 0]])
        R = self._rotation_matrix(self.rx.get(), self.ry.get(), self.rz.get())
        rot = (R @ square.T).T

        # Draw edges + vertices
        for i in range(4):
            p1, p2 = rot[i], rot[(i+1) % 4]
            self.ax.plot([p1[0], p2[0]], [p1[1], p2[1]], [p1[2], p2[2]],
                         color="#c084fc", linewidth=2)
        self.ax.scatter(rot[:, 0], rot[:, 1], rot[:, 2],
                        color="#f0abfc", s=40, zorder=5)

        self.ax.set_xlim(-1.5, 1.5)
        self.ax.set_ylim(-1.5, 1.5)
        self.ax.set_zlim(-1.5, 1.5)
        self.canvas.draw()

# 5. ROTATE CUBE IN 3D
class RotateCubeView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG)
        self.controller = controller

        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=20, pady=10)
        tk.Button(header, text="← Back",
                  command=lambda: controller.show("MainMenuView"),
                  bg=ENTRY_BG, fg=TEXT, font=FONT_SM, relief="flat",
                  cursor="hand2").pack(side="left")
        tk.Label(header, text="Rotate Cube (3D)", font=FONT_H1,
                 bg=BG, fg=ACCENT).pack(side="left", padx=20)

        self.fig = plt.Figure(figsize=(5.5, 4.5), facecolor=BG)
        self.ax = self.fig.add_subplot(111, projection='3d')
        self._style_ax()

        canvas = FigureCanvasTkAgg(self.fig, master=self)
        canvas.get_tk_widget().pack(pady=5)
        self.canvas = canvas

        ctrl = tk.Frame(self, bg=BG)
        ctrl.pack(pady=6)
        self.rx = self._slider(ctrl, "X°", 0)
        self.ry = self._slider(ctrl, "Y°", 1)
        self.rz = self._slider(ctrl, "Z°", 2)

        self._draw()

    def _slider(self, parent, label, col):
        tk.Label(parent, text=label, bg=BG, fg=TEXT,
                 font=FONT_BODY).grid(row=0, column=col*2, padx=(10, 2))
        s = tk.Scale(parent, from_=0, to=360, orient="horizontal",
                     bg=BG, fg=TEXT, troughcolor=ENTRY_BG,
                     highlightthickness=0, length=160,
                     command=lambda _: self._draw())
        s.grid(row=0, column=col*2+1, padx=(0, 10))
        return s

    def _style_ax(self):
        self.ax.set_facecolor(BG)
        self.fig.patch.set_facecolor(BG)
        for pane in [self.ax.xaxis.pane, self.ax.yaxis.pane, self.ax.zaxis.pane]:
            pane.fill = False
        self.ax.tick_params(colors=TEXT, labelsize=7)

    def _rotation_matrix(self, rx, ry, rz):
        rx, ry, rz = np.radians([rx, ry, rz])
        Rx = np.array([[1, 0, 0],
                       [0, np.cos(rx), -np.sin(rx)],
                       [0, np.sin(rx),  np.cos(rx)]])
        Ry = np.array([[ np.cos(ry), 0, np.sin(ry)],
                       [0, 1, 0],
                       [-np.sin(ry), 0, np.cos(ry)]])
        Rz = np.array([[np.cos(rz), -np.sin(rz), 0],
                       [np.sin(rz),  np.cos(rz), 0],
                       [0, 0, 1]])
        return Rz @ Ry @ Rx

    def _draw(self):
        self.ax.cla()
        self._style_ax()

        verts = np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],
                           [-1,-1, 1],[1,-1, 1],[1,1, 1],[-1,1, 1]], dtype=float)
        R = self._rotation_matrix(self.rx.get(), self.ry.get(), self.rz.get())
        verts = (R @ verts.T).T

        faces_idx = [[0,1,2,3],[4,5,6,7],[0,1,5,4],
                     [2,3,7,6],[0,3,7,4],[1,2,6,5]]
        polys = [[verts[i] for i in f] for f in faces_idx]
        pc = Poly3DCollection(polys, alpha=0.25,
                              facecolor="#facc15", edgecolor="#fde68a")
        self.ax.add_collection3d(pc)

        edges = [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),
                 (0,4),(1,5),(2,6),(3,7)]
        for a, b in edges:
            self.ax.plot(*zip(verts[a], verts[b]), color="#fde68a", linewidth=1.2)

        lim = 2
        self.ax.set_xlim(-lim, lim); self.ax.set_ylim(-lim, lim); self.ax.set_zlim(-lim, lim)
        self.canvas.draw()

# 6. ROCKETS TO THE MOON
class RocketView(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg=BG)
        self.controller = controller
        self._anim = None
        self._running = False

        header = tk.Frame(self, bg=BG)
        header.pack(fill="x", padx=20, pady=8)
        tk.Button(header, text="← Back",
                  command=self._go_back,
                  bg=ENTRY_BG, fg=TEXT, font=FONT_SM, relief="flat",
                  cursor="hand2").pack(side="left")
        tk.Label(header, text="Ernest & Kernest Travel to the Moon!",
                 font=FONT_H1, bg=BG, fg=ACCENT).pack(side="left", padx=20)

        # Plot
        self.fig = plt.Figure(figsize=(5.5, 4.0), facecolor=BG)
        self.ax  = self.fig.add_subplot(111, facecolor=BG)
        self._style_ax()
        self.canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas.get_tk_widget().pack()

        # Status
        self.status = tk.Label(self, text="Press Launch!", font=FONT_H2,
                               bg=BG, fg=TEXT)
        self.status.pack(pady=4)

        # Countdown
        self.countdown_lbl = tk.Label(self, text="", font=("Segoe UI", 20, "bold"),
                                      bg=BG, fg=ACCENT)
        self.countdown_lbl.pack()

        # Buttons
        btns = tk.Frame(self, bg=BG)
        btns.pack(pady=6)
        self.launch_btn = mk_btn(btns, "Launch!", self._start_countdown)
        self.launch_btn.pack(side="left", padx=8)
        mk_btn(btns, "Reset", self._reset, bg=ENTRY_BG).pack(side="left", padx=8)

        self._init_positions()

    def _style_ax(self):
        self.ax.set_facecolor("#050510")
        self.fig.patch.set_facecolor(BG)
        self.ax.tick_params(colors=TEXT)
        for spine in self.ax.spines.values():
            spine.set_color(GRID_CLR)

    def _init_positions(self):
        self.moon_pos  = np.array([50.0, 95.0])
        self.e_pos     = np.array([35.0, 5.0])
        self.k_pos     = np.array([65.0, 5.0])
        self.e_vel     = np.array([0.0, 0.0])
        self.k_vel     = np.array([0.0, 0.0])
        self.step_count = 0
        self.landed     = False

    def _start_countdown(self):
        if self._running:
            return
        self.launch_btn.config(state="disabled")
        self._countdown(5)

    def _countdown(self, n):
        if n > 0:
            self.countdown_lbl.config(text=str(n))
            self.after(1000, lambda: self._countdown(n - 1))
        else:
            self.countdown_lbl.config(text="Launch!")
            self.after(400, lambda: self.countdown_lbl.config(text=""))
            self._launch()

    def _launch(self):
        self._running = True
        self.status.config(text="Rockets launched!")
        self._play_music()
        self._animate()

    def _play_music(self):
        if not PYGAME_AVAILABLE:
            return
        try:
            # Generate a simple beep tone
            import numpy as np
            sample_rate = 44100
            duration = 0.3
            freq = 880
            t = np.linspace(0, duration, int(sample_rate * duration), False)
            wave = (np.sin(2 * np.pi * freq * t) * 32767).astype(np.int16)
            stereo = np.column_stack([wave, wave])
            pygame.mixer.init(frequency=sample_rate, size=-16, channels=2)
            sound = pygame.sndarray.make_sound(stereo)
            sound.play()
        except Exception:
            pass

    def _animate(self):
        if not self._running or self.landed:
            return

        moon = self.moon_pos
        # Move Ernest toward moon, avoiding Kernest
        self._move_rocket("ernest")
        self._move_rocket("kernest")

        self._draw_frame()
        self.step_count += 1

        # Check landing
        e_dist = np.linalg.norm(self.e_pos - moon)
        k_dist = np.linalg.norm(self.k_pos - moon)
        if e_dist < 4 and k_dist < 4:
            self.landed = True
            self._running = False
            self.status.config(text="Both rockets reached the Moon!")
            messagebox.showinfo("Mission Complete!",
                                "Ernest and Kernest have reached the Moon!")
            self._play_music()
            self.launch_btn.config(state="normal")
            return
        elif e_dist < 4:
            self.status.config(text="Ernest reached the Moon!")
        elif k_dist < 4:
            self.status.config(text="Kernest reached the Moon!")

        self.after(80, self._animate)

    def _move_rocket(self, who):
        moon = self.moon_pos
        if who == "ernest":
            pos = self.e_pos
            other = self.k_pos
        else:
            pos = self.k_pos
            other = self.e_pos

        direction = moon - pos
        dist_moon = np.linalg.norm(direction)
        if dist_moon > 0:
            direction = direction / dist_moon

        # Repulsion from other rocket
        diff = pos - other
        dist_other = np.linalg.norm(diff)
        if 0 < dist_other < 10:
            direction += (diff / dist_other) * (10 / dist_other)

        speed = 0.7
        move = direction * speed
        if who == "ernest":
            self.e_pos = self.e_pos + move
        else:
            self.k_pos = self.k_pos + move

    def _draw_frame(self):
        self.ax.cla()
        self._style_ax()

        # Stars background
        rng = np.random.default_rng(42)
        sx = rng.uniform(0, 100, 80)
        sy = rng.uniform(0, 100, 80)
        self.ax.scatter(sx, sy, c="white", s=1, alpha=0.5, zorder=0)

        # Moon
        moon_circle = plt.Circle(self.moon_pos, 5, color="#d1d5db", zorder=3)
        self.ax.add_patch(moon_circle)

        # Rockets
        self.ax.scatter(*self.e_pos, color="#34d399", s=80, zorder=5, label="Ernest's Rocket")
        self.ax.scatter(*self.k_pos, color="#f87171", s=80, zorder=5, label="Kernest's Rocket")

        # Trails
        self.ax.plot([35, self.e_pos[0]], [5, self.e_pos[1]],
                     color="#34d399", alpha=0.3, linewidth=1)
        self.ax.plot([65, self.k_pos[0]], [5, self.k_pos[1]],
                     color="#f87171", alpha=0.3, linewidth=1)

        self.ax.set_xlim(0, 100)
        self.ax.set_ylim(0, 100)
        self.ax.legend(loc="upper left", facecolor=PANEL,
                       labelcolor=TEXT, fontsize=8)
        self.canvas.draw()

    def _reset(self):
        self._running = False
        self.landed = False
        self._init_positions()
        self._draw_frame()
        self.status.config(text="Press Launch!")
        self.countdown_lbl.config(text="")
        self.launch_btn.config(state="normal")

    def on_show(self):
        self._draw_frame()

    def _go_back(self):
        self._running = False
        self.controller.show("MainMenuView")


if __name__ == "__main__":
    app = App()
    app.mainloop()