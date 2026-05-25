def sumar_rango_recursivo(lista, pi, pf):
    if pi > pf:
        return 0
        
    if pi - 1 >= len(lista):
        return 0

    valor_actual = lista[pi - 1]
    
    return valor_actual + sumar_rango_recursivo(lista, pi + 1, pf)

if __name__ == "__main__":
    try:
        cantidad = int(input("Ingrese la cantidad de números para la lista: "))
        
        if cantidad <= 0:
            print("Error: La cantidad debe ser un número entero mayor a 0.")
            exit()
            
        mi_lista = []
        for i in range(cantidad):
            num = int(input(f"Ingrese el número para la posición {i + 1}: "))
            mi_lista.append(num)
            
        print(f"\nLista creada: {mi_lista}")
        
        pos_inicial = int(input("Ingrese la posición inicial (PI): "))
        pos_final = int(input("Ingrese la posición final (PF): "))
        
        if pos_inicial <= 0 or pos_final <= 0:
            print("Error: Las posiciones deben ser mayores a 0.")
            exit()
        if pos_inicial > pos_final:
            print("Error: PI no puede ser mayor que PF.")
            exit()
        if pos_inicial > len(mi_lista):
            print("Error: La posición inicial está fuera del rango de la lista.")
            exit()
            
        resultado = sumar_rango_recursivo(mi_lista, pos_inicial, pos_final)
        print(f"Resultado = {resultado}")
        
    except ValueError:
        print("Error: Ingrese únicamente números enteros válidos.")