
def tabla_excel(costos, asignacion, oferta, demanda):
    # Obtiene el número de filas (proveedores) y columnas (clientes)
    m = len(costos)
    n = len(costos[0])

    # ==========================================
    #   CREACIÓN DE ENCABEZADOS (C1, C2, ...)
    # ==========================================
    encabezados = []
    for j in range(n):
        # Si la demanda de una columna está cerrada (0),
        # se marca con un asterisco para indicar su desactivación.
        if demanda[j] == 0:
            encabezados.append(f"{('C'+str(j+1)+'*'):^10}")
        else:
            encabezados.append(f"{('C'+str(j+1)):^10}")

    # ==========================================
    #   CONSTRUCCIÓN DEL CUERPO DE LA TABLA
    # ==========================================
    inner = ""
    inner += "           " + "".join(encabezados) + "   Oferta\n"

    # Línea separadora principal
    inner += "-" * (11 + 10 * n + 9) + "\n"

    # ==========================================
    #   RECORRIDO DE CADA FILA (PROVEEDOR)
    # ==========================================
    for i in range(m):
        fila_cerrada = (oferta[i] == 0)  # Fila cerrada si su oferta es 0

        # Formato del nombre P1, P2... (con * si está cerrada)
        if fila_cerrada:
            fila = f"P{i+1}*   |"
        else:
            fila = f"P{i+1:<5} |"

        # ==========================================
        #   RECORRIDO DE CADA CELDA DE COSTO Y ASIGNACIÓN
        # ==========================================
        for j in range(n):
            c = costos[i][j]       # Costo de transporte
            x = asignacion[i][j]   # Cantidad asignada

            # Se muestra SIEMPRE en formato costo(asignación) incluso si es 0
            celda = f"{c:.0f}({x:.0f})"

            # Marca especial si la fila o columna están cerradas
            if fila_cerrada:
                celda += "*"
            if demanda[j] == 0:
                celda += "*"

            # La celda se agrega centrada a 10 caracteres
            fila += f"{celda:^10}"

        # Finaliza la fila agregando la oferta total
        fila += f"   | {oferta[i]:<5.0f}\n"
        inner += fila

    # Línea separadora después del cuerpo
    inner += "-" * (11 + 10 * n + 9) + "\n"

    # ==========================================
    #   LÍNEA DE DEMANDAS
    # ==========================================
    dem_str = []
    for j in range(n):
        # Si la demanda está cerrada se marca con *
        if demanda[j] == 0:
            dem_str.append(f"{(str(demanda[j])+'*'):^10}")
        else:
            dem_str.append(f"{demanda[j]:^10.0f}")

    inner += "Demanda  " + " ".join(dem_str) + "\n"

    # ==========================================
    #   TOTALES
    # ==========================================
    total_oferta = sum(oferta)
    total_demanda = sum(demanda)

    inner += "-" * (11 + 10 * n + 9) + "\n"
    inner += f"Totales: Oferta = {total_oferta}   |   Demanda = {total_demanda}\n"

    # ==========================================
    #   CREACIÓN DEL RECUADRO TIPO EXCEL
    # ==========================================
    lines = inner.splitlines()
    width = max(len(l) for l in lines)  # Ancho máximo del contenido

    # Parte superior del recuadro
    top = "╔" + "═" * (width + 2) + "╗"
    # Parte inferior
    bottom = "╚" + "═" * (width + 2) + "╝"

    # Construcción final del recuadro
    out = top + "\n"
    for l in lines:
        # Cada línea dentro del recuadro con padding
        out += f"║ {l.ljust(width)} ║\n"
    out += bottom + "\n"

    # Se devuelve toda la tabla en formato string
    return out
