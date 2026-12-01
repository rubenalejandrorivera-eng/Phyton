# ==============================================================================
# BLOQUE 1: DEFINICIÓN DE GENERADORES (Control de estado y evaluación perezosa)
# ==============================================================================


# 'def' define una función, pero como contiene la palabra clave 'yield' en su interior,
# Python NO la trata como una función normal, sino como una "función generadora".
def generar_perfumeria():
    # Inicializamos una variable local entera en 1.
    # DUDA COMÚN: "¿Esta variable se reinicia cada vez que pido un turno?"
    # RESPUESTA: No. Esta línea solo se ejecuta la PRIMERA vez que se avanza el generador.
    # Después, Python congela el entorno local en memoria (el frame de ejecución)
    # y recuerda exactamente qué valor tenía 'numero'.
    numero = 1


    # Iniciamos un bucle infinito controlado.
    # DUDA COMÚN: "¿Un 'while True' no va a colgar o congelar mi computadora?"
    # RESPUESTA: No, porque dentro del bucle existe un 'yield'. El 'yield' actúa como un
    # freno de mano: detiene la ejecución y devuelve el control al programa principal
    # hasta que alguien vuelva a pedir explícitamente el siguiente dato.
    while True:
        # 'yield' hace dos cosas simultáneamente:
        # 1. Entrega (retorna) el string formateado (f-string) hacia afuera. Ejemplo: "P-1".
        # 2. Pausa la función en esta línea exacta y guarda todas sus variables locales en RAM.
        yield f"P-{numero}"


        # Esta línea NO se ejecuta inmediatamente después del yield.
        # Se ejecutará únicamente cuando se vuelva a invocar 'next()' sobre este generador.
        # Incrementa el contador en 1 (equivale a: numero = numero + 1) antes de volver
        # a evaluar el 'while True' y chocar de nuevo con el 'yield'.
        numero += 1




# Repetimos la misma lógica exacta para el área de Farmacia.
# Al estar en una función separada, su variable 'numero' vive en un ámbito (scope)
# totalmente aislado del generador de perfumería.
def generar_farmacia():
    numero = 1
    while True:
        yield f"F-{numero}"
        numero += 1




# Repetimos la misma lógica para Cosmética.
# NOTA DE INGENIERÍA: En un entorno de producción, podríamos haber creado una sola
# función 'generar_turno(prefijo)' y pasarle "P", "F" o "C" como argumento para
# evitar repetir código (principio DRY: Don't Repeat Yourself).
def generar_cosmetica():
    numero = 1
    while True:
        yield f"C-{numero}"
        numero += 1




# ==============================================================================
# BLOQUE 2: INSTANCIACIÓN EN MEMORIA
# ==============================================================================


# DUDA COMÚN: "¿Aquí ya se ejecutó el 'while True' y se generó el 'P-1'?"
# RESPUESTA: No. Al llamar a una función generadora con paréntesis '()', Python NO
# ejecuta ni una sola línea de su código interno. Lo que hace es crear un
# "objeto generador" (un iterador) en la memoria RAM y asignarlo a la variable.
turno_perfumeria = generar_perfumeria()
turno_farmacia = generar_farmacia()
turno_cosmetica = generar_cosmetica()




# ==============================================================================
# BLOQUE 3: DEFINICIÓN DEL DECORADOR (Funciones de Orden Superior)
# ==============================================================================


# En Python, las funciones son "ciudadanos de primera clase": pueden pasarse como
# argumentos a otras funciones, guardarse en variables o retornarse como resultado.
# 'decorar_ticket' es una función que recibe OTRA función ('funcion_entrega') como parámetro.
def decorar_ticket(funcion_entrega):


    # Definimos una función interna (anidada) llamada 'envoltura' (wrapper).
    # Esta función será la que realmente se ejecute cuando llamemos a 'imprimir_ticket'.
    # Recibe 'generador_area' porque la función original que vamos a envolver necesita ese dato.
    def envoltura(generador_area):
        # 1. Lógica previa: Se ejecuta ANTES de la función original.
        # '\n' es un carácter de escape que inserta un salto de línea (un Enter).
        print("\n*********************************")
        print("         SU TURNO ES:")


        # 2. Ejecución de la función original: Aquí llamamos a la función que recibimos
        # por parámetro ('funcion_entrega'), pasándole el generador que recibió 'envoltura'.
        funcion_entrega(generador_area)


        # 3. Lógica posterior: Se ejecuta DESPUÉS de que la función original termine su trabajo.
        print("   Aguarde y será atendido")
        print("*********************************\n")


    # Devolvemos la función 'envoltura' SIN paréntesis.
    # DUDA COMÚN: "¿Por qué no lleva paréntesis 'return envoltura()'?"
    # RESPUESTA: Porque no queremos ejecutarla en este momento, queremos devolver el objeto
    # función listo para ser usado más adelante cuando el usuario pida un ticket.
    return envoltura




# ==============================================================================
# BLOQUE 4: APLICACIÓN DEL DECORADOR Y CONSUMO DEL GENERADOR
# ==============================================================================


# El símbolo '@' es "azúcar sintáctico" (syntactic sugar).
# Escribir '@decorar_ticket' justo encima de 'def imprimir_ticket...' es exactamente
# equivalente a escribir esta línea después de definir la función:
# imprimir_ticket = decorar_ticket(imprimir_ticket)
# Es decir, sobrescribe el nombre 'imprimir_ticket' con la función 'envoltura'.
@decorar_ticket
def imprimir_ticket(generador_area):
    # 'next()' es una función integrada (built-in) de Python que toma un iterador/generador
    # y fuerza su ejecución hasta encontrar el próximo 'yield'.
    # Cuando lo encuentra, extrae el valor ("P-1", "F-1", etc.), lo imprime con espacios
    # para centrarlo visualmente y vuelve a congelar el generador.
    print(f"            {next(generador_area)}")