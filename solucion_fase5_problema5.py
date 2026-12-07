# Fase 5 - Problema 5
# Calculo de horas laborales semanales
# Matriz con los nombres de los recursos
# y las horas trabajadas de lunes a viernes

matriz_recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Luis", 9, 9, 9, 9, 9],
    ["Marta", 7, 8, 8, 7, 8],
    ["Carlos", 10, 10, 10, 10, 10]
]
def calcular_total_semanal(recurso):
    total = 0
    for dia in range(1, 6):
        total += recurso[dia]
    return total
def clasificar_jornada(total_horas):
    if total_horas > 40:
        return "Horas extras"
    else:
        return "Horario estándar"
def mostrar_resultados(matriz):
    print("REPORTE DE HORAS LABORALES SEMANALES")
    print("-----------------------------------")
    for recurso in matriz:
        nombre = recurso[0]
        total = calcular_total_semanal(recurso)
        clasificacion = clasificar_jornada(total)
        print("Recurso:", nombre)
        print("Total de horas:", total)
        print("Clasificación:", clasificacion)
        print("-----------------------------------")
def main():
    mostrar_resultados(matriz_recursos)

# Ejecución principal del programa
if __name__ == "__main__":
    main()