
# Contiene las funciones principales para resolver el problema
# de transporte mediante el método de Costo Mínimo:
#   - costo_minimo_pasos(): genera la solución inicial paso a paso
#   - balancear(): ajusta oferta/demanda cuando no coinciden
#   - costo_total(): calcula el costo total de la solución generada
# Este archivo trabaja en conjunto con formato.py e interfaz.py.

from formato import tabla_excel


# ===========================
#   MÉTODO DE COSTO MÍNIMO
# ===========================
def costo_minimo_pasos(costos, oferta, demanda):
    """
    Parámetros:
        costos (matriz): matriz original de costos
        oferta (lista): suministros por origen
        demanda (lista): requerimientos por destino

    Retorna:
        asignacion (matriz): matriz con las cantidades asignadas a cada celda
        pasos (lista): textos con el detalle paso a paso del algoritmo
    """

    # Cantidad de orígenes y destinos
    m = len(oferta)
    n = len(demanda)

    # Copias de oferta y demanda para no alterar las originales
    oferta_rest = oferta[:]
    demanda_rest = demanda[:]

    # Matriz donde se almacenarán las asignaciones realizadas
    asignacion = [[0 for _ in range(n)] for _ in range(m)]

    # Lista donde se guardarán los pasos descriptivos del método
    pasos = []
    iteracion = 1

    # Bucle principal del método de costo mínimo
    while True:
        # Se busca el costo más bajo entre las celdas con oferta y demanda disponibles
        minimo = float("inf")
        pos_i = pos_j = -1

        for i in range(m):
            for j in range(n):
                # Solo se consideran celdas válidas: oferta > 0 y demanda > 0
                if oferta_rest[i] > 0 and demanda_rest[j] > 0:
                    if costos[i][j] < minimo:
                        minimo = costos[i][j]
                        pos_i, pos_j = i, j

        # Si no se encontró ninguna celda válida, el proceso terminó
        if pos_i == -1:
            break

        # Se asigna la cantidad máxima posible a la celda con menor costo
        x = min(oferta_rest[pos_i], demanda_rest[pos_j])
        asignacion[pos_i][pos_j] = x

        # Se descuenta la asignación de la oferta y demanda restantes
        oferta_rest[pos_i] -= x
        demanda_rest[pos_j] -= x

        # Construcción del texto explicativo de esta iteración
        paso = ""
        paso += f"\n===================== ITERACIÓN {iteracion} =====================\n\n"
        paso += f"Celda seleccionada:   c(P{pos_i+1}, C{pos_j+1}) = {minimo}\n"
        paso += f"Asignación realizada: x = {x}\n\n"
        paso += "TABLA DESPUÉS DE LA ASIGNACIÓN:\n"
        paso += tabla_excel(costos, asignacion, oferta_rest, demanda_rest) + "\n"

        # Se guarda el paso y se incrementa la iteración
        pasos.append(paso)
        iteracion += 1

    # Se devuelve la matriz final de asignaciones y todos los pasos del proceso
    return asignacion, pasos


# ===========================
#   BALANCEO DEL PROBLEMA
# ===========================
def balancear(costos, oferta, demanda):
    """
    Asegura que oferta y demanda sean iguales, requisito fundamental
    para el problema de transporte. Si no están balanceadas:
      - Se agrega una fila ficticia si falta oferta.
      - Se agrega una columna ficticia si falta demanda.
    Se agregan costos 0 a las celdas ficticias.
    """

    total_oferta = sum(oferta)
    total_demanda = sum(demanda)

    # Copias profundas para no alterar los datos originales
    costos_bal = [fila[:] for fila in costos]
    oferta_bal = oferta[:]
    demanda_bal = demanda[:]

    # Caso 1: El problema ya está balanceado
    if total_oferta == total_demanda:
        return costos_bal, oferta_bal, demanda_bal

    # Caso 2: Falta oferta → se agrega un origen ficticio
    if total_demanda > total_oferta:
        diff = total_demanda - total_oferta
        oferta_bal.append(diff)                  # nueva oferta faltante
        costos_bal.append([0] * len(demanda))    # fila con costos 0
        return costos_bal, oferta_bal, demanda_bal

    # Caso 3: Falta demanda → se agrega un destino ficticio
    diff = total_oferta - total_demanda
    demanda_bal.append(diff)                     # nueva demanda faltante
    for fila in costos_bal:
        fila.append(0)                           # columna con costos 0

    return costos_bal, oferta_bal, demanda_bal


# ===========================
#   CÁLCULO DEL COSTO TOTAL
# ===========================
def costo_total(costos, asignacion):
    """
    Calcula el costo total multiplicando cada asignación por su costo correspondiente.
    """
    total = 0
    for i in range(len(costos)):
        for j in range(len(costos[0])):
            total += costos[i][j] * asignacion[i][j]
    return total
