import os
import tkinter as tk

v = tk.Tk()
v.title("Semáforo Navideño")
v.geometry("360x400")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
archivos = [
    "arbol.gif",   # Estado 0: Verde (avanzar)
    "regalo.gif",  # Estado 1: Dorado/Ámbar (precaución)
    "santa.gif",   # Estado 2: Rojo (alto)
]

# (fondo_ventana, color_panel, color_boton, texto_boton, etiqueta)
estados = [
    ("#0F3D2E", "#195E46", "#C62828", "Siguiente (Regalo)", "Árbol - Verde"),
    ("#4A3500", "#7A5800", "#1B5E20", "Siguiente (Santa)",  "Regalo - Dorado"),
    ("#4A0E17", "#7A1624", "#D4AF37", "Siguiente (Árbol)",  "Santa - Rojo"),
]

def cargar_gif(ruta, delay_ms=110):
    """Carga todos los frames de un GIF usando solo tkinter."""
    if not os.path.exists(ruta):
        return [], delay_ms

    frames = []
    idx = 0
    while True:
        try:
            frame = tk.PhotoImage(file=ruta, format=f"gif -index {idx}")
            # Opcional: reducir tamaño si es muy grande
            # frame = frame.subsample(2, 2)
            frames.append(frame)
            idx += 1
        except tk.TclError:
            break
    return frames, delay_ms

gifs = [cargar_gif(os.path.join(BASE_DIR, nombre)) for nombre in archivos]

indice = 0
frame_idx = 0
anim_job = None

panel = tk.Frame(v, padx=20, pady=20)
panel.pack(expand=True, fill="both")

visor_img = tk.Label(panel, bd=0)
visor_img.pack(pady=(10, 8))

estado_lbl = tk.Label(panel, font=("Arial", 14, "bold"))
estado_lbl.pack(pady=(0, 18))

btn = tk.Button(
    panel,
    font=("Arial", 12, "bold"),
    fg="#FFFFFF",
    relief="flat",
    padx=18,
    pady=10,
    cursor="hand2",
)
btn.pack()

def animar_frame():
    global frame_idx, anim_job
    frames, delay = gifs[indice]
    _, tarjeta, _, _, _ = estados[indice]

    if frames:
        frame_idx = frame_idx % len(frames)
        img = frames[frame_idx]
        visor_img.configure(image=img, bg=tarjeta, text="")
        visor_img.image = img
        frame_idx += 1
        anim_job = v.after(delay, animar_frame)
    else:
        visor_img.configure(
            text=f"[Falta {archivos[indice]}]",
            font=("Arial", 13, "bold"),
            fg="#FFD54F",
            bg=tarjeta,
            image="",
        )

def aplicar_estado():
    global frame_idx, anim_job
    if anim_job is not None:
        v.after_cancel(anim_job)
        anim_job = None

    frame_idx = 0
    fondo, tarjeta, color_btn, texto_btn, desc = estados[indice]

    v.configure(bg=fondo)
    panel.configure(bg=tarjeta)
    estado_lbl.configure(text=desc, bg=tarjeta, fg="#FFF8E7")
    btn.configure(text=texto_btn, bg=color_btn, activebackground=color_btn)

    animar_frame()

def cambiar():
    global indice
    indice = (indice + 1) % len(estados)
    aplicar_estado()

btn.configure(command=cambiar)
aplicar_estado()

v.mainloop()