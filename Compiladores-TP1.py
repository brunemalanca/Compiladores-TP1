import re
import os


def ejecutar_analisis(entrada):
    # Misma Expresión Regular organizada con grupos nombrados (?P<NOMBRE>patron)
    patron_regex = r'''(?x)
        (?P<COMENTARIO>//.*) |
        (?P<PALABRARESERVADA>\b(if|then|else|while|for|def|return|int|float|string|bool)\b) |
        (?P<CADENA>"[^"]*"|'[^']*') |
        (?P<DECIMALINVALIDO>\d+\.\d+\.[\d\.]+) |
        (?P<IDENTIFICADORINVALIDO>\d+[a-zA-Z_][a-zA-Z0-9_]*) |
        (?P<IDENTIFICADOR>[a-zA-Z_][a-zA-Z0-9_]*) |
        (?P<OPERADORRELACIONAL>==|>=|<=|!=|>|<) |
        (?P<ASIGNACION>=) |
        (?P<NUMERODECIMAL>\d+\.\d+) |
        (?P<NUMERO>\d+) |
        (?P<OPERADORARITMETICO>[+\-*/%]) |
        (?P<DELIMITADOR>[()\[\]{};,.]) |
        (?P<ESPACIO>\s+) |
        (?P<ERRORLEXICO>.)
    '''

    regex = re.compile(patron_regex)

    print(f"\n{'LINEA':<5} | {'COLUMNA':<7} | {'TOKEN':<28} | {'LEXEMA':<15}")
    print("-" * 65)

    linea = 1
    ultima_nueva_linea = 0
    total_tokens = 0
    total_errores = 0

    # re.finditer() equivale al while (matcher.find()) de Java
    for match in regex.finditer(entrada):
        inicio = match.start()

        # Recálculo de línea y columna
        for i in range(ultima_nueva_linea, inicio):
            if entrada[i] == '\n':
                linea += 1
                ultima_nueva_linea = i + 1
        columna = inicio - ultima_nueva_linea + 1

        grupo = match.lastgroup  # Devuelve el nombre del grupo capturado
        lexema = match.group(grupo)

        # Manejo de Errores
        if grupo == "DECIMALINVALIDO":
            total_errores += 1
            print(f"{linea:<5} | {columna:<7} | {'ERROR_DECIMAL_MALFORMADO':<28} | {lexema:<15}")
        elif grupo == "IDENTIFICADORINVALIDO":
            total_errores += 1
            print(f"{linea:<5} | {columna:<7} | {'ERROR_IDENTIFICADOR_INVALIDO':<28} | {lexema:<15}")
        elif grupo == "ERRORLEXICO":
            total_errores += 1
            print(f"{linea:<5} | {columna:<7} | {'ERROR_CARACTER_NO_PERMITIDO':<28} | {lexema:<15}")

        # Manejo de Tokens Válidos (ignorando espacios)
        elif grupo != "ESPACIO":
            total_tokens += 1
            print(f"{linea:<5} | {columna:<7} | {grupo:<28} | {lexema:<15}")

    # Impresión de Estadísticas Finales
    print("\n==========================================")
    print("        ESTADÍSTICAS DEL ANÁLISIS         ")
    print("==========================================")
    print(f"Total de líneas analizadas : {linea}")
    print(f"Total de tokens válidos   : {total_tokens}")
    print(f"Total de errores léxicos   : {total_errores}")
    print("==========================================")


def main():
    opcion = ""
    while opcion != "3":
        print("\n==========================================")
        print("   ANALIZADOR LÉXICO - MENÚ PRINCIPAL   ")
        print("==========================================")
        print("1. Ingresar código por teclado")
        print("2. Cargar código desde archivo (programa.txt)")
        print("3. Salir")
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            entrada = input("\nIngrese la cadena o código a analizar:\n")
            ejecutar_analisis(entrada)
        elif opcion == "2":
            if os.path.exists("programa.txt"):
                with open("programa.txt", "r", encoding="utf-8") as archivo:
                    entrada = archivo.read()
                print("\n--- Leyendo contenido de 'programa.txt' ---")
                ejecutar_analisis(entrada)
            else:
                print("\n[ERROR] No se encontró el archivo 'programa.txt'")
        elif opcion == "3":
            print("\n¡Saliendo del programa!")
        else:
            print("\nOpción inválida. Intente de nuevo.")


if __name__ == "__main__":
    main()