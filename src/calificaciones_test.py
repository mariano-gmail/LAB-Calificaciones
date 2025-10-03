from calificaciones import *

def test_nota_teoria(t1, t2):
    print("Probando función nota_teoria")
    nota = nota_teoria(t1, t2)
    print(f"La media de {t1} y {t2} es {nota}.")

def test_nota_cuatrimestre(t1, t2, p):
    print("Probando función nota_cuatrimestre")
    nota = nota_cuatrimestre(t1, t2, p)
    print(f"{t1}, {t2}, {p} ==> {nota}")

def test_nota_continua(notas_teoria, notas_practica):
    print("Probando función nota_continua")
    nota = nota_continua(notas_teoria, notas_practica)
    print(f"notas teoria: {notas_teoria}. notas prácticas: {notas_practica} ==> {nota}")

if __name__ == '__main__':
    #test_nota_teoria(9.1, 7.2)
    #test_nota_teoria(None, 3.0)
    #test_nota_cuatrimestre(9.1, 7.2, 8.1)
    test_nota_continua( (9.6, 9.9, 10.0, 9.8), (9.7, 9.5) )