# 🎄 Semáforo Navideño (Tkinter)

Pequeña aplicación de escritorio en **Python + Tkinter** que simula un semáforo temático navideño alternando entre estados con paleta de colores dinámica y animaciones en formato **GIF**.

## ✨ Características

- Ciclo de 3 estados navideños:
  - **Árbol (Verde / Avanzar):** `arbol.gif`
  - **Regalo (Dorado / Precaución):** `regalo.gif`
  - **Santa (Rojo / Alto):** `santa.gif`
- Reproducción frame a frame con `PhotoImage` y `after()` sin dependencias externas obligatorias.
- Cancelación limpia de temporizadores (`after_cancel`) al cambiar de estado para evitar superposiciones.
- Rutas relativas basadas en `__file__` para ejecutarlo desde terminal, IDE o doble clic.

## 📁 Estructura del proyecto

```text
semaforo-navideno-tkinter/
├── semaforo_navideno.py
├── README.md
├── .gitignore
└── assets/
    ├── arbol.gif
    ├── regalo.gif
    └── santa.gif
```

## 🚀 Requisitos y ejecución

- **Python 3.x** con `tkinter` instalado (incluido en la mayoría de distribuciones oficiales).

```bash
python semaforo_navideno.py
```

## 🛠️ Notas técnicas

- Si tus GIFs tienen optimizaciones complejas o transparencia parcial que no se renderiza bien con `tk.PhotoImage`, puedes apoyarte en `Pillow` (`Image` / `ImageSequence`).
- Si algún archivo `.gif` no está presente, la interfaz muestra un aviso en el visor sin detener la aplicación.

## 📄 Licencia

Proyecto de uso educativo y personal.
