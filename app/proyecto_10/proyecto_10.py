# ==============================================================================
# BLOQUE 1: IMPORTACIÓN MODULAR (Separación de responsabilidades)
# ==============================================================================


# 'from ... import ...' busca el archivo 'turnero_farmacia.py' (o el paquete con ese nombre)
# en el mismo directorio y extrae únicamente los objetos que necesitamos en memoria.
#
# DUDA COMÚN: "¿Si importo 'turno_perfumeria', se reinicia su contador cada vez que lo uso aquí?"
# RESPUESTA: No. Al ejecutar esta línea 'from ... import', Python lee 'turnero_farmacia.py'
# UNA SOLA VEZ, crea los tres generadores en memoria RAM y aquí simplemente estamos
# trayendo una referencia (un acceso directo) a esos mismos objetos vivos.
from turnero_farmacia import (
    turno_perfumeria,
    turno_farmacia,
    turno_cosmetica,
    imprimir_ticket
)




# ==============================================================================
# BLOQUE 2: CAPTURA Y VALIDACIÓN DE ENTRADAS (Programación Defensiva)
# ==============================================================================


def pedir_area():
    # Creamos un bucle infinito para atrapar al usuario hasta que ingrese un dato válido.
    # La única forma de escapar de este 'while True' es llegando al 'return opcion'.
    while True:
        # Interfaz visual en consola (CLI)
        print("=========================================")
        print("   DISPENSADOR DE TURNOS - FARMACIA")
        print("=========================================")
        print("[1] Perfumería")
        print("[2] Farmacia")
        print("[3] Cosmética")
        print("[4] Salir del sistema")


        # ----------------------------------------------------------------------
        # ESTRUCTURA COMPLETA DE MANEJO DE EXCEPCIONES (try - except - else - finally)
        # ----------------------------------------------------------------------
        
        # 'try': Aquí colocamos el código "peligroso" que puede fallar porque depende
        # de un factor externo impredecible (lo que escriba el humano en el teclado).
        try:
            # 1. 'input()' detiene el programa, espera a que el usuario escriba y presione Enter.
            #    IMPORTANTE: 'input()' SIEMPRE devuelve un texto (str), incluso si escribes "1".
            # 2. 'int()' intenta convertir ese texto a un número entero.
            #    Si el usuario escribe "abc" o deja vacío y da Enter, 'int()' falla
            #    inmediatamente y lanza una excepción interna llamada 'ValueError'.
            opcion = int(input("\nSeleccione el área deseada (1-4): "))
            
            # Si 'int()' tuvo éxito, ahora validamos la regla de negocio (rango permitido).
            # Usamos una tupla '(1, 2, 3, 4)' en lugar de una lista '[1, 2, 3, 4]' porque
            # las tuplas son inmutables y ocupan menos memoria para validaciones rápidas.
            if opcion not in (1, 2, 3, 4):
                # 'raise' permite disparar un error de forma intencional y manual.
                # DUDA COMÚN: "¿Para qué provocar un error a propósito?"
                # RESPUESTA: Para unificar la salida. Si el usuario escribe "99" (un entero válido,
                # pero opción inválida), forzamos un 'ValueError' para que salte exactamente
                # al mismo bloque 'except' que atrapa las letras, evitando duplicar mensajes de error.
                raise ValueError("Número fuera de rango")
                
        # 'except ValueError': Es la red de seguridad. Si dentro del 'try' ocurrió un ValueError
        # (ya sea porque 'int()' falló con letras o porque nosotros ejecutamos 'raise'),
        # Python salta aquí sin cerrar el programa abruptamente (sin "crashear").
        except ValueError:
            print("\n⚠️ Error de entrada: Por favor, ingrese únicamente un número válido entre 1 y 4.\n")
            
        # 'else': Este bloque es opcional en Python y muchos programadores lo olvidan.
        # Se ejecuta ÚNICA Y EXCLUSIVAMENTE si el bloque 'try' terminó limpio, sin errores.
        else:
            # Al ejecutar 'return opcion', rompemos el bucle 'while True' y devolvemos
            # el número entero limpio (1, 2, 3 o 4) a quien haya llamado a 'pedir_area()'.
            return opcion
            
        # 'finally': Este bloque se ejecuta SIEMPRE, ocurra un error o no, e INCLUSO
        # antes de que el 'return' del 'else' abandone la función.
        finally:
            # 'pass' es una instrucción nula (no hace nada). Se usa cuando la sintaxis
            # exige escribir algo en el bloque, pero aún no tenemos lógica que ejecutar allí
            # (por ejemplo, cerrar una base de datos o guardar un log de auditoría).
            pass




# ==============================================================================
# BLOQUE 3: ORQUESTACIÓN PRINCIPAL Y ENRUTAMIENTO (match-case)
# ==============================================================================


def iniciar_dispensador():
    # Este bucle mantiene el kiosco o pantalla táctil encendida para atender
    # a infinitos clientes uno detrás de otro.
    while True:
        # Llamamos a 'pedir_area()'. El programa se pausa ahí hasta que el usuario
        # elija una opción válida. Cuando la elige, el resultado se guarda en 'seleccion'.
        seleccion = pedir_area()


        # 'match - case' (Structural Pattern Matching, disponible desde Python 3.10).
        # Es la alternativa moderna, limpia y más legible a encadenar múltiples 'if / elif / else'.
        # Evalúa el valor de 'seleccion' y salta directamente al caso que coincida.
        match seleccion:
            case 1:
                # Pasamos el objeto generador 'turno_perfumeria' (sin paréntesis)
                # a la función decorada 'imprimir_ticket'.
                imprimir_ticket(turno_perfumeria)
            case 2:
                imprimir_ticket(turno_farmacia)
            case 3:
                imprimir_ticket(turno_cosmetica)
            case 4:
                print("\n👋 Cerrando dispensador de turnos. ¡Gracias por su visita!")
                # 'break' rompe el bucle 'while True' de 'iniciar_dispensador()'.
                # Al no quedar más código debajo, el programa finaliza ordenadamente.
                break




# ==============================================================================
# BLOQUE 4: PUNTO DE ENTRADA SEGURO (Entry Point)
# ==============================================================================


# DUDA COMÚN: "¿Qué significa esta línea tan rara con guiones bajos y para qué sirve?"
# RESPUESTA: '__name__' es una variable especial automática que Python crea en cada archivo.
# - Si ejecutas ESTE archivo directamente (ej: 'python main.py'), Python asigna a '__name__'
#   el valor exacto de "__main__". La condición es Verdadera y arranca el programa.
# - Si otro archivo en el futuro hace 'import main' para reutilizar la función 'pedir_area()',
#   Python asigna a '__name__' el valor "main". La condición será Falsa y evitará que
#   el dispensador arranque solo al ser importado.
if __name__ == "__main__":
    iniciar_dispensador()