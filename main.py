from biseccion import biseccion
from busqueda_aleatoria import aleatorio
from falsa_posicion import falsa_posicion
from interpolacion_cuadratica import interpolacion_cuadratica
from newton import newton
from razon_dorada import seccion_dorada
from matplotlib.figure import Figure
import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
 
x_sym, y_sym = sp.symbols("x y")
 
# Paleta de colores 
BG_DARK    = "#0f1117"   # fondo principal
BG_CARD    = "#1a1d27"   # tarjetas / panel contenido
SIDEBAR_BG = "#13151f"   # barra lateral
ACCENT     = "#4f8ef7"   # azul acento
ACCENT2    = "#6c63ff"   # violeta secundario
TEXT_PRI   = "#e8eaf0"   # texto principal
TEXT_SEC   = "#6b7280"   # texto secundario
ENTRY_BG   = "#22263a"   # fondo inputs
ENTRY_FG   = "#c9d1e0"
BORDER     = "#2a2f45"
SUCCESS    = "#34d399"   # resultado ok
BTN_BG     = "#4f8ef7"
BTN_HOV    = "#3b7de8"
 
METHODS = [
    ("", "Aleatorio"),
    ("",  "Bisección"),
    ("",  "Falsa Posición"),
    ("",  "Interpolación\n Cuadrática"),
    ("",  "Newton"),
    ("",  "Sección Dorada"),
]
 
#  Utilidades
 
def parse_numpy_1d(s):
    return sp.lambdify(x_sym, sp.sympify(s), "numpy")
 
def parse_numpy_2d(s):
    return sp.lambdify([x_sym, y_sym], sp.sympify(s), "numpy")
 
def parse_sympy(s):
    return sp.sympify(s)
 
def show_dataframe(parent, df, title="Resultados"):
    win = tk.Toplevel(parent)
    win.title(title)
    win.configure(bg=BG_DARK)
    style = ttk.Style(win)
    style.theme_use("clam")
    style.configure("Dark.Treeview",
                    background=BG_CARD, foreground=TEXT_PRI,
                    rowheight=22, fieldbackground=BG_CARD,
                    bordercolor=BORDER, borderwidth=0)
    style.configure("Dark.Treeview.Heading",
                    background=BORDER, foreground=ACCENT,
                    relief="flat", font=("Courier New", 9, "bold"))
    style.map("Dark.Treeview", background=[("selected", ACCENT2)])
 
    cols = list(df.columns)
    tree = ttk.Treeview(win, columns=cols, show="headings",
                        style="Dark.Treeview")
    for c in cols:
        tree.heading(c, text=c)
        tree.column(c, width=110, anchor="center")
    for _, row in df.iterrows():
        tree.insert("", "end",
                    values=[f"{v:.6g}" if isinstance(v, float) else v
                            for v in row])
    vsb = ttk.Scrollbar(win, orient="vertical", command=tree.yview)
    hsb = ttk.Scrollbar(win, orient="horizontal", command=tree.xview)
    tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
    tree.grid(row=0, column=0, sticky="nsew")
    vsb.grid(row=0, column=1, sticky="ns")
    hsb.grid(row=1, column=0, sticky="ew")
    win.rowconfigure(0, weight=1); win.columnconfigure(0, weight=1)
 
def plot_1d(parent, func_str, x_range=(-10, 10), title="Función"):
    try:
        np_f = parse_numpy_1d(func_str)
        xs = np.linspace(x_range[0], x_range[1], 500)
        ys = np_f(xs)
        win = tk.Toplevel(parent); win.title(title)
        win.configure(bg=BG_DARK)
        fig, ax = plt.subplots(figsize=(6, 4))
        fig.patch.set_facecolor(BG_CARD)
        ax.set_facecolor(BG_DARK)
        ax.plot(xs, ys, color=ACCENT, linewidth=2)
        ax.axhline(0, color=TEXT_SEC, linewidth=0.8, linestyle="--")
        ax.set_title(f"f(x) = {func_str}", color=TEXT_PRI)
        ax.set_xlabel("x", color=TEXT_SEC); ax.set_ylabel("f(x)", color=TEXT_SEC)
        ax.tick_params(colors=TEXT_SEC)
        for spine in ax.spines.values(): spine.set_edgecolor(BORDER)
        ax.grid(True, alpha=0.15, color=BORDER)
        canvas = FigureCanvasTkAgg(fig, master=win)
        canvas.draw(); canvas.get_tk_widget().pack(fill="both", expand=True)
    except Exception as e:
        messagebox.showerror("Error gráfica", str(e), parent=parent)
 
def plot_error(parent, df, title="Error"):
    if df is None or "Error" not in df.columns: return
    win = tk.Toplevel(parent); win.title(title)
    win.configure(bg=BG_DARK)
    fig, ax = plt.subplots(figsize=(6, 4))
    fig.patch.set_facecolor(BG_CARD); ax.set_facecolor(BG_DARK)
    ax.plot(df["Error"].values, marker="o", color="#f97316",
            linewidth=1.5, markersize=4)
    ax.set_title("Error por iteración", color=TEXT_PRI)
    ax.set_xlabel("Iteración", color=TEXT_SEC); ax.set_ylabel("Error", color=TEXT_SEC)
    ax.tick_params(colors=TEXT_SEC)
    for spine in ax.spines.values(): spine.set_edgecolor(BORDER)
    ax.grid(True, alpha=0.15, color=BORDER)
    canvas = FigureCanvasTkAgg(fig, master=win)
    canvas.draw(); canvas.get_tk_widget().pack(fill="both", expand=True)
 
def plot_3d(parent, func_str, x_range, y_range, title="3D"):
    try:
        from mpl_toolkits.mplot3d import Axes3D
        np_f = parse_numpy_2d(func_str)
        xs = np.linspace(x_range[0], x_range[1], 60)
        ys = np.linspace(y_range[0], y_range[1], 60)
        X, Y = np.meshgrid(xs, ys)
        Z = np_f(X, Y)
        win = tk.Toplevel(parent); win.title(title)
        win.configure(bg=BG_DARK)
        fig = plt.figure(figsize=(7, 5)); fig.patch.set_facecolor(BG_CARD)
        ax = fig.add_subplot(111, projection="3d")
        ax.set_facecolor(BG_DARK)
        ax.plot_surface(X, Y, Z, cmap="cool", alpha=0.9)
        ax.set_title(f"f(x,y) = {func_str}", color=TEXT_PRI)
        ax.tick_params(colors=TEXT_SEC)
        canvas = FigureCanvasTkAgg(fig, master=win)
        canvas.draw(); canvas.get_tk_widget().pack(fill="both", expand=True)
    except Exception as e:
        messagebox.showerror("Error 3D", str(e), parent=parent)
 
 
# Componentes UI 
 
def styled_label(parent, text, size=9, color=TEXT_SEC, bold=False):
    w = tk.font.Font(weight="bold") if bold else None
    lbl = tk.Label(parent, text=text, bg=BG_CARD, fg=color,
                   font=("Consolas", size, "bold" if bold else "normal"))
    return lbl
 
def styled_entry(parent, var, width=30):
    return tk.Entry(parent, textvariable=var, width=width,
                    bg=ENTRY_BG, fg=ENTRY_FG, insertbackground=ACCENT,
                    relief="flat", bd=0, highlightthickness=1,
                    highlightbackground=BORDER, highlightcolor=ACCENT,
                    font=("Consolas", 9))
 
def make_field(parent, label, row, default=""):
    tk.Label(parent, text=label, bg=BG_CARD, fg=TEXT_SEC,
             font=("Consolas", 9), anchor="w").grid(
        row=row*2, column=0, columnspan=2, sticky="w", padx=18, pady=(10, 1))
    var = tk.StringVar(value=default)
    e = styled_entry(parent, var)
    e.grid(row=row*2+1, column=0, columnspan=2, sticky="ew",
           padx=18, pady=(0, 2))
    return var
 
def result_box(parent, row):
    tk.Label(parent, text="Resultado", bg=BG_CARD, fg=ACCENT,
             font=("Consolas", 9, "bold"), anchor="w").grid(
        row=row*2, column=0, columnspan=2, sticky="w", padx=18, pady=(12, 1))
    var = tk.StringVar()
    e = tk.Entry(parent, textvariable=var, state="readonly", width=30,
                 readonlybackground="#0d2b1f", fg=SUCCESS,
                 relief="flat", bd=0, highlightthickness=1,
                 highlightbackground=SUCCESS, highlightcolor=SUCCESS,
                 font=("Consolas", 10, "bold"))
    e.grid(row=row*2+1, column=0, columnspan=2, sticky="ew",
           padx=18, pady=(0, 4))
    return var
 
def calc_button(parent, row, cmd):
    btn = tk.Button(parent, text="  CALCULAR  ", command=cmd,
                    bg=BTN_BG, fg="white", activebackground=BTN_HOV,
                    activeforeground="white", relief="flat", bd=0,
                    font=("Consolas", 9, "bold"), cursor="hand2",
                    padx=10, pady=6)
    btn.grid(row=row*2+1, column=0, columnspan=2, pady=(16, 6))
    return btn
 
 
# Paneles de cada método
 
def build_aleatorio(panel, root):
    f_v    = make_field(panel, "f(x, y)",     0, "y - x - 2*x**2 - 2*x*y - y**2")
    xmin_v = make_field(panel, "x_lower",     1, "-2")
    xmax_v = make_field(panel, "x_upper",     2, "2")
    ymin_v = make_field(panel, "y_lower",     3, "1")
    ymax_v = make_field(panel, "y_upper",     4, "3")
    iter_v = make_field(panel, "Iteraciones", 5, "1000")
    res_v  = result_box(panel, 6)
 
    def run():
        try:
            s = f_v.get()
            np_f = parse_numpy_2d(s)
            lx = (float(xmax_v.get()), float(xmin_v.get()))
            ly = (float(ymax_v.get()), float(ymin_v.get()))
            df = aleatorio(lx, ly, int(iter_v.get()), np_f)
            b = df.iloc[-1]
            res_v.set(f"x={b['Max x']:.6g},  y={b['Max y']:.6g}")
            show_dataframe(root, df, "Aleatorio – Tabla")
            plot_3d(root, s, (float(xmin_v.get()), float(xmax_v.get())),
                             (float(ymin_v.get()), float(ymax_v.get())), "Aleatorio")
        except Exception as e: messagebox.showerror("Error", str(e))
    calc_button(panel, 7, run)
 
def build_biseccion(panel, root):
    f_v   = make_field(panel, "f(x)",  0, "3*x**2 - 120*x + 100")
    xu_v  = make_field(panel, "xu",    1, "45")
    xl_v  = make_field(panel, "xl",    2, "35")
    err_v = make_field(panel, "Error", 3, "0.000001")
    res_v = result_box(panel, 4)
 
    def run():
        try:
            s = f_v.get(); np_f = parse_numpy_1d(s)
            xu, xl = float(xu_v.get()), float(xl_v.get())
            xr, df = biseccion(np_f, xu, xl, float(err_v.get()))
            if xr is None: messagebox.showwarning("Sin raíz", "No hay cambio de signo."); return
            res_v.set(f"{xr:.8g}")
            show_dataframe(root, df, "Bisección – Tabla")
            plot_1d(root, s, (min(xl,xu)-1, max(xl,xu)+1), "Bisección")
            plot_error(root, df, "Bisección – Error")
        except Exception as e: messagebox.showerror("Error", str(e))
    calc_button(panel, 5, run)
 
def build_falsa_posicion(panel, root):
    f_v   = make_field(panel, "f(x)",  0, "x**3 - 6*x**2 + 11*x - 6")
    xu_v  = make_field(panel, "xu",    1, "4")
    xl_v  = make_field(panel, "xl",    2, "0")
    err_v = make_field(panel, "Error", 3, "0.01")
    res_v = result_box(panel, 4)
 
    def run():
        try:
            s = f_v.get(); np_f = parse_numpy_1d(s)
            xu, xl = float(xu_v.get()), float(xl_v.get())
            xr, df = falsa_posicion(np_f, xu, xl, float(err_v.get()))
            if xr is None: messagebox.showwarning("Sin raíz", "No hay cambio de signo."); return
            res_v.set(f"{xr:.8g}")
            if df is not None and not df.empty:
                show_dataframe(root, df, "Falsa Posición – Tabla")
                plot_error(root, df, "Falsa Posición – Error")
            plot_1d(root, s, (min(xl,xu)-1, max(xl,xu)+1), "Falsa Posición")
        except Exception as e: messagebox.showerror("Error", str(e))
    calc_button(panel, 5, run)
 
def build_interpolacion(panel, root):
    f_v    = make_field(panel, "f(x)",            0, "-x**2 + 10*x")
    x0_v   = make_field(panel, "x0",              1, "-4")
    x1_v   = make_field(panel, "x1",              2, "0")
    x2_v   = make_field(panel, "x2",              3, "4")
    err_v  = make_field(panel, "Error",            4, "0.0000001")
    mode_v = make_field(panel, "Mode (1=max 2=min)", 5, "1")
    res_v  = result_box(panel, 6)
 
    def run():
        try:
            s = f_v.get(); np_f = parse_numpy_1d(s)
            x0,x1,x2 = float(x0_v.get()),float(x1_v.get()),float(x2_v.get())
            xr, df = interpolacion_cuadratica(x0,x1,x2,np_f,float(err_v.get()),int(mode_v.get()))
            res_v.set(f"{xr:.8g}")
            show_dataframe(root, df, "Interpolación – Tabla")
            plot_1d(root, s, (min(x0,x2)-1, max(x0,x2)+1), "Interpolación Cuadrática")
            plot_error(root, df, "Interpolación – Error")
        except Exception as e: messagebox.showerror("Error", str(e))
    calc_button(panel, 7, run)
 
def build_newton(panel, root):
    f_v    = make_field(panel, "f(x)",                  0, "x**3 - 2*x - 5")
    xi_v   = make_field(panel, "Valor inicial",          1, "2.5")
    mode_v = make_field(panel, "Mode (0=raíz 1=optim)",  2, "0")
    err_v  = make_field(panel, "Error",                  3, "0.0001")
    res_v  = result_box(panel, 4)
 
    def run():
        try:
            s = f_v.get(); sym_f = parse_sympy(s)
            xi = float(xi_v.get())
            xr, df = newton(sym_f, xi, int(mode_v.get()), float(err_v.get()))
            res_v.set(f"{xr:.8g}")
            show_dataframe(root, df, "Newton – Tabla")
            plot_1d(root, s, (xi-5, xi+5), "Newton")
            plot_error(root, df, "Newton – Error")
        except Exception as e: messagebox.showerror("Error", str(e))
    calc_button(panel, 5, run)
 
def build_seccion_dorada(panel, root):
    f_v    = make_field(panel, "f(x)",            0, "-x**2 + 10*x")
    xu_v   = make_field(panel, "xu",              1, "4")
    xl_v   = make_field(panel, "xl",              2, "-4")
    err_v  = make_field(panel, "Error",           3, "0.00001")
    mode_v = make_field(panel, "Mode (1=max 2=min)", 4, "1")
    res_v  = result_box(panel, 5)
 
    def run():
        try:
            s = f_v.get(); np_f = parse_numpy_1d(s)
            xu, xl = float(xu_v.get()), float(xl_v.get())
            xr, df = seccion_dorada(np_f, xu, xl, float(err_v.get()), int(mode_v.get()))
            res_v.set(f"{xr:.8g}")
            show_dataframe(root, df, "Sección Dorada – Tabla")
            plot_1d(root, s, (min(xl,xu)-1, max(xl,xu)+1), "Sección Dorada")
            plot_error(root, df, "Sección Dorada – Error")
        except Exception as e: messagebox.showerror("Error", str(e))
    calc_button(panel, 6, run)
 
 
BUILDERS = [
    build_aleatorio,
    build_biseccion,
    build_falsa_posicion,
    build_interpolacion,
    build_newton,
    build_seccion_dorada,
]
 
 
# main
 
def main():
    import tkinter.font as tkfont
 
    root = tk.Tk()
    root.title("Métodos de Optimización")
    root.configure(bg=BG_DARK)
    root.geometry("720x580")
    root.resizable(False, False)
 
    # ── Layout: sidebar izquierda + contenido derecha
    sidebar = tk.Frame(root, bg=SIDEBAR_BG, width=200)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)
 
    content_outer = tk.Frame(root, bg=BG_DARK)
    content_outer.pack(side="left", fill="both", expand=True)
 
    # Header del sidebar
    hdr = tk.Frame(sidebar, bg=SIDEBAR_BG)
    hdr.pack(fill="x", padx=0, pady=0)
 
    tk.Label(hdr, text="⟁", bg=SIDEBAR_BG, fg=ACCENT,
             font=("Consolas", 22)).pack(pady=(22, 0))
    tk.Label(hdr, text="OPTIMIZACIÓN", bg=SIDEBAR_BG, fg=TEXT_PRI,
             font=("Consolas", 10, "bold")).pack()
    tk.Label(hdr, text="numérica", bg=SIDEBAR_BG, fg=TEXT_SEC,
             font=("Consolas", 8)).pack(pady=(0, 14))
 
    # Separador
    tk.Frame(sidebar, bg=BORDER, height=1).pack(fill="x", padx=16, pady=(0, 10))
 
    # Contenido scrollable
    canvas_area = tk.Canvas(content_outer, bg=BG_DARK,
                            highlightthickness=0, bd=0)
    canvas_area.pack(fill="both", expand=True, padx=20, pady=20)
 
    panels = {}
    active_btn = [None]
    active_idx = [None]
 
    def show_panel(idx):
        # ocultar todos los paneles
        for p in panels.values():
            p.place_forget()
        # restaurar botón anterior
        if active_btn[0]:
            active_btn[0].configure(bg=SIDEBAR_BG, fg=TEXT_SEC)
        # actualizar activo
        active_idx[0] = idx
        panels[idx].place(in_=canvas_area, x=0, y=0, relwidth=1, relheight=1)
 
    # Crear botones del sidebar y paneles
    for i, (icon, label) in enumerate(METHODS):
        # panel contenedor
        panel = tk.Frame(canvas_area, bg=BG_CARD, bd=0)
        panel.columnconfigure(0, weight=1)
        panel.columnconfigure(1, weight=1)
        panels[i] = panel
 
         # header del panel
        clean_label = label.replace("\n", " ")
        hdr_panel = tk.Frame(panel, bg=ACCENT2, height=42)
        hdr_panel.pack(fill="x"); hdr_panel.pack_propagate(False)
        tk.Label(hdr_panel, text=f"{icon}  {clean_label.upper()}",
                 bg=ACCENT2, fg="white",
                 font=("Consolas", 10, "bold")).pack(side="left", padx=16)

        # sub-frame exclusivo para grid (evita conflicto con pack del header)
        fields_frame = tk.Frame(panel, bg=BG_CARD)
        fields_frame.pack(fill="both", expand=True)
        fields_frame.columnconfigure(0, weight=1)
        fields_frame.columnconfigure(1, weight=1)

        # construir campos dentro del sub-frame
        BUILDERS[i](fields_frame, root)
 
        # botón sidebar
        btn_frame = tk.Frame(sidebar, bg=SIDEBAR_BG)
        btn_frame.pack(fill="x")
 
        btn = tk.Button(
            btn_frame,
            text=f"  {icon}  {label}",
            anchor="w",
            bg=SIDEBAR_BG, fg=TEXT_SEC,
            activebackground=BG_CARD, activeforeground=TEXT_PRI,
            relief="flat", bd=0, cursor="hand2",
            font=("Consolas", 9),
            padx=8, pady=8,
        )
        btn.pack(fill="x")
 
        def make_cmd(idx, b):
            def cmd():
                show_panel(idx)
                active_btn[0] = b
                b.configure(bg=BG_CARD, fg=ACCENT)
                # marca lateral
                for c in sidebar.winfo_children():
                    if isinstance(c, tk.Frame):
                        for w in c.winfo_children():
                            if isinstance(w, tk.Button) and w is not b:
                                w.configure(bg=SIDEBAR_BG, fg=TEXT_SEC)
            return cmd
 
        btn.configure(command=make_cmd(i, btn))
 
        # hover
        btn.bind("<Enter>", lambda e, b=btn: b.configure(bg=BG_CARD) if b is not active_btn[0] else None)
        btn.bind("<Leave>", lambda e, b=btn: b.configure(bg=SIDEBAR_BG) if b is not active_btn[0] else None)
 
    # Mostrar el primero por defecto
    first_btn = sidebar.winfo_children()[-len(METHODS)]
    # Activar Bisección como inicio (índice 1)
    show_panel(0)
 
    # Footer sidebar
    tk.Frame(sidebar, bg=BORDER, height=1).pack(fill="x", padx=16, side="bottom", pady=6)
    tk.Label(sidebar, text="v1.0", bg=SIDEBAR_BG, fg=TEXT_SEC,
             font=("Consolas", 7)).pack(side="bottom", pady=2)
 
    root.mainloop()
 
 
if __name__ == "__main__":
    main()