import os

def mostrar_codigo(ruta_script):
    # Asegúrate de que la ruta al script es absoluta
    ruta_script_absoluta = os.path.abspath(ruta_script)
    try:
        with open(ruta_script_absoluta, 'r') as archivo:
            print(f"\n--- Código de {ruta_script} ---\n")
            print(archivo.read())
            print(f"\n--- Fin del código de {ruta_script} ---\n")
    except FileNotFoundError:
        print("El archivo no se encontró.")
    except Exception as e:
        print(f"Ocurrió un error al leer el archivo: {e}")

def mostrar_menu():
    # Define la ruta base donde se encuentra el dashboard.py
    ruta_base = os.path.dirname(__file__)

    opciones = {}

    while True:
        print("\n==========================================")
        print("      UNIVERSIDAD ESTATAL AMAZÓNICA")
        print("     DASHBOARD DE TAREAS - JAIRO SAYAY")
        print("==========================================")

        # Buscar las carpetas dentro del directorio (Unidad 1, Unidad 2, etc.)
        carpetas = [d for d in os.listdir(ruta_base) if os.path.isdir(os.path.join(ruta_base, d)) and not d.startswith('.') and d != '__pycache__']
        carpetas.sort()

        if not carpetas:
            print("\nNo se encontraron carpetas. Crea carpetas (ej. 'Unidad 1') para empezar.")
        
        # Mostrar menú principal
        for i, carpeta in enumerate(carpetas):
            print(f"{i + 1} - {carpeta}")
        print("0 - Salir")

        eleccion = input("\nElige una opción: ")

        if eleccion == '0':
            print("Saliendo... ¡Hasta luego, Jairo!")
            break
        
        try:
            indice = int(eleccion) - 1
            if 0 <= indice < len(carpetas):
                carpeta_seleccionada = carpetas[indice]
                ruta_carpeta = os.path.join(ruta_base, carpeta_seleccionada)
                
                # Listar scripts Python dentro de la carpeta seleccionada
                scripts = [f for f in os.listdir(ruta_carpeta) if f.endswith('.py')]
                
                if not scripts:
                    print(f"\nNo hay scripts Python en {carpeta_seleccionada}.")
                else:
                    while True:
                        print(f"\n--- Scripts en {carpeta_seleccionada} ---")
                        for j, script in enumerate(scripts):
                            print(f"{j + 1} - {script}")
                        print("0 - Regresar")
                        
                        eleccion_script = input("\nElige un script para ver/ejecutar: ")
                        
                        if eleccion_script == '0':
                            break
                        
                        try:
                            idx_script = int(eleccion_script) - 1
                            if 0 <= idx_script < len(scripts):
                                nombre_script = scripts[idx_script]
                                ruta_script = os.path.join(ruta_carpeta, nombre_script)
                                
                                print("\n¿Qué deseas hacer?")
                                print("1 - Ver código")
                                print("2 - Ejecutar código")
                                accion = input("Selecciona (1 o 2): ")

                                if accion == '1':
                                    mostrar_codigo(ruta_script)
                                    input("\nPresiona Enter para continuar...")
                                elif accion == '2':
                                    print(f"\n--- Ejecutando {nombre_script} ---\n")
                                    # Ejecutar el script
                                    os.system(f"python \"{ruta_script}\"")
                                    input("\nPresiona Enter para continuar...")
                            else:
                                print("Opción no válida.")
                        except ValueError:
                            print("Ingresa un número válido.")
            else:
                print("Opción no válida.")
        except ValueError:
            print("Ingresa un número válido.")

if __name__ == "__main__":
    mostrar_menu()