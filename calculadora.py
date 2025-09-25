# aqui pediremos los numeros y el operador
# luego usaremos un if para saber que hacer con los numeros
# luego mostraremos el resultado

while True:
    try:
        numero1 = float(input("Ingrese el primer numero: "))
        numero2 = float(input("Ingrese el segundo numero: "))
    except ValueError:
        print("Entrada invalida. Debe ingresar numeros.")
        continue

    operador = input("Ingrese el operador (+, -, *, /): ").strip()

    if operador == "+":
        resultado = numero1 + numero2
    elif operador == "-":
        resultado = numero1 - numero2
    elif operador == "*":
        resultado = numero1 * numero2
    elif operador == "/":
        if numero2 == 0:
            print("No se puede dividir por cero")
            continue
        resultado = numero1 / numero2
    else:
        print("Operador invalido")
        continue

    print(f"El resultado es: {resultado}")

    # el usuario decide si desea hacer otra operacion
    # si desea hacer otra operacion, se repetira el proceso
    # si no desea hacer otra operacion, se terminara el programa 
    otra = input("¿Desea hacer otra operacion? (s/n): ").strip().lower()
    if otra != "s":
        print("¡Hasta luego!")
        break
