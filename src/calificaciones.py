def nota_teoria(t1, t2):
    t1 = convierte_a_cero(t1)
    t2 = convierte_a_cero(t2)
    return (t1 + t2) / 2

def convierte_a_cero(valor):
    if valor is None:
        valor = 0
    return valor

def nota_cuatrimestre(t1, t2, p):
    t1 = convierte_a_cero(t1)
    t2 = convierte_a_cero(t2)
    p = convierte_a_cero(p)

    if nota_teoria(t1, t2) >= 4:
        nota = 0.15 * t1 + 0.15 * t2 + 0.7 * p
    else:
        nota = 0
    return nota

def nota_continua(notas_teoria, notas_práctica):
    c1 = nota_cuatrimestre(notas_teoria[0], notas_teoria[1], notas_práctica[0])
    c2 = nota_cuatrimestre(notas_teoria[2], notas_teoria[3], notas_práctica[1])
    if c1 >= 5 and c2 >= 5:
        nota = (c1 + c2) / 2
    else:
        nota = min(0, (c1 + c2)/2)
    return nota