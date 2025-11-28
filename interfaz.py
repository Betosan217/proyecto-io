

import tkinter as tk
from tkinter import messagebox

# Importación de funciones necesarias desde otros módulos del proyecto
from metodos import costo_minimo_pasos, balancear, costo_total
from formato import tabla_excel


class App:
    """
    Clase principal de la aplicación.
    Maneja la interfaz gráfica, la captura de datos y la ejecución del método.
    """
    def __init__(self, root):
        # Configuración de la ventana principal
        self.root = root
        self.root.title("Método de Costo Mínimo")

        # ----- BARRA SUPERIOR -----
        # Contiene los campos para definir filas, columnas y los botones
        barra = tk.Frame(root, pady=10)
        barra.pack()

        # Campo para ingresar cantidad de filas (fuentes)
        tk.Label(barra, text="Filas: ").grid(row=0, column=0)
        self.e_p = tk.Entry(barra, width=5)
        self.e_p.grid(row=0, column=1)

        # Campo para ingresar cantidad de columnas (destinos)
        tk.Label(barra, text="Columnas: ").grid(row=0, column=2)
        self.e_c = tk.Entry(barra, width=5)
        self.e_c.grid(row=0, column=3)

        # Botón para generar la tabla de entrada
        tk.Button(barra, text="Crear tabla", command=self.crear_tabla).grid(row=0, column=4, padx=10)

        # Botón para resolver el problema
        tk.Button(
            barra, text="Resolver", command=self.resolver,
            bg="#0080ff", fg="white"
        ).grid(row=0, column=5, padx=20)

        # Marco donde se insertará la tabla generada dinámicamente
        self.frame_tabla = tk.Frame(root)
        self.frame_tabla.pack()

        # Área de texto donde se imprimirán los pasos y resultados
        self.text = tk.Text(
            root, height=35, width=120,
            bg="white", fg="black", font=("Consolas", 10)
        )
        self.text.pack()

        # Listas donde se almacenarán las referencias a las celdas creadas
        self.cost_entries = []     # Entradas de costos
        self.oferta_entries = []   # Entradas de oferta
        self.demanda_entries = []  # Entradas de demanda

    # ----------------------------------------------------------
    # FUNCIÓN PARA CREAR LA TABLA DINÁMICAMENTE
    # ----------------------------------------------------------
    def crear_tabla(self):
        """
        Crea una matriz editable (costos, oferta, demanda) según
        las filas y columnas especificadas por el usuario.
        """

        # Elimina cualquier tabla previa
        for w in self.frame_tabla.winfo_children():
            w.destroy()

        # Validación de entrada
        try:
            m = int(self.e_p.get())  # Número de filas
            n = int(self.e_c.get())  # Número de columnas
        except ValueError:
            messagebox.showerror("Error", "Ingresa números enteros.")
            return

        # Reinicio de referencias de entradas
        self.cost_entries = []
        self.oferta_entries = []
        self.demanda_entries = []

        # ----- Encabezado de columnas -----
        tk.Label(self.frame_tabla, text="").grid(row=0, column=0)
        for j in range(n):
            tk.Label(self.frame_tabla, text=f"C{j+1}").grid(row=0, column=j+1)
        tk.Label(self.frame_tabla, text="Oferta").grid(row=0, column=n+1)

        # ----- Filas de costos y oferta -----
        for i in range(m):
            # Etiqueta de la fila (P1, P2, ...)
            tk.Label(self.frame_tabla, text=f"P{i+1}").grid(row=i+1, column=0)

            fila_costos = []

            # Entradas de costos
            for j in range(n):
                e = tk.Entry(self.frame_tabla, width=6)
                e.grid(row=i+1, column=j+1)
                fila_costos.append(e)
            self.cost_entries.append(fila_costos)

            # Entrada de oferta por fila
            e_of = tk.Entry(self.frame_tabla, width=6)
            e_of.grid(row=i+1, column=n+1)
            self.oferta_entries.append(e_of)

        # ----- Fila de demanda -----
        tk.Label(self.frame_tabla, text="Demanda").grid(row=m+1, column=0)
        for j in range(n):
            e = tk.Entry(self.frame_tabla, width=6)
            e.grid(row=m+1, column=j+1)
            self.demanda_entries.append(e)

    # ----------------------------------------------------------
    # FUNCIÓN PARA RESOLVER EL PROBLEMA
    # ----------------------------------------------------------
    def resolver(self):
        """
        Recoge los datos ingresados por el usuario, ejecuta el método de Costo Mínimo,
        imprime paso a paso el proceso y muestra la matriz final.
        """

        # Validación de que la tabla existe
        if not self.cost_entries:
            messagebox.showerror("Error", "Primero crea la tabla.")
            return

        m = len(self.cost_entries)
        n = len(self.cost_entries[0])

        # Lectura de datos ingresados por el usuario
        try:
            costos = [
                [float(self.cost_entries[i][j].get()) for j in range(n)]
                for i in range(m)
            ]
            oferta = [float(e.get()) for e in self.oferta_entries]
            demanda = [float(e.get()) for e in self.demanda_entries]
        except ValueError:
            messagebox.showerror("Error", "Todos los valores deben ser numéricos.")
            return

        # ----- Balanceo (por si oferta != demanda) -----
        costos_b, oferta_b, demanda_b = balancear(costos, oferta, demanda)

        # ----- Ejecución del método de Costo Mínimo -----
        asignacion, pasos = costo_minimo_pasos(costos_b, oferta_b, demanda_b)

        # Cálculo del costo total
        Z = costo_total(costos_b, asignacion)

        # ----- Cálculo de iteraciones teóricas -----
        iter_real = len(pasos)
        m_b = len(oferta_b)
        n_b = len(demanda_b)
        basicas_teoricas = m_b + n_b - 1  # Fórmula estándar

        # Limpia el área de texto
        self.text.delete("1.0", tk.END)

        # Imprime cada paso generado por el método
        for p in pasos:
            self.text.insert(tk.END, p + "\n")

        # ----- Resultado final -----
        self.text.insert(tk.END, "\n============= MATRIZ FINAL =============\n")
        self.text.insert(
            tk.END,
            tabla_excel(costos_b, asignacion, oferta_b, demanda_b)
        )
        self.text.insert(tk.END, f"\nCosto Total = {Z}\n")

        # Comparación teórica vs real
        self.text.insert(tk.END, f"n + m - 1 = {basicas_teoricas}\n")
        self.text.insert(tk.END, f"Iteraciones realizadas = {iter_real}\n")

        # Validación si coincide con la teoría
        if iter_real == basicas_teoricas:
            self.text.insert(tk.END, "La solución es correcta\n")
        else:
            self.text.insert(tk.END, "NO coincide (posible degeneración)\n")
