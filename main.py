import tkinter as tk            # Importa la librería gráfica Tkinter
from interfaz import App        # Importa la clase App definida en interfaz.py

# Punto de entrada principal del programa
if __name__ == "__main__":
    root = tk.Tk()              # Crea la ventana principal de la aplicación
    App(root)                   # Inicializa la interfaz gráfica pasando la ventana como contenedor
    root.mainloop()             # Inicia el ciclo principal de eventos de Tkinter
