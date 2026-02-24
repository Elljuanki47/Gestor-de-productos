from colorama import Fore, Back, Style, init
import funciones
import sql

#███╗   ███╗███████╗███╗   ██╗██╗   ██╗
#████╗ ████║██╔════╝████╗  ██║██║   ██║
#██╔████╔██║█████╗  ██╔██╗ ██║██║   ██║
#██║╚██╔╝██║██╔══╝  ██║╚██╗██║██║   ██║
#██║ ╚═╝ ██║███████╗██║ ╚████║╚██████╔╝
#╚═╝     ╚═╝╚══════╝╚═╝  ╚═══╝ ╚═════╝ 
                                      

def imprimir_menu():
    print(Fore.CYAN + Style.BRIGHT + "═" * 35 + Back.RESET)
    print(Fore.YELLOW + Style.BRIGHT + "          MENU PRINCIPAL" + Back.RESET)
    print(Fore.CYAN + Style.BRIGHT + "═" * 35 + Back.RESET)

    print(Fore.MAGENTA + "1." + Fore.GREEN + " Agregar producto" + Back.RESET)
    print(Fore.MAGENTA + "2." + Fore.GREEN + " Ver productos" + Back.RESET)
    print(Fore.MAGENTA + "3." + Fore.GREEN + " Actualizar producto por ID" + Back.RESET)
    print(Fore.MAGENTA + "4." + Fore.RED + " Eliminar producto por ID" + Back.RESET)
    print(Fore.MAGENTA + "5." + Fore.BLUE + " Buscar producto por ID" + Back.RESET)
    print(Fore.MAGENTA + "6." + Fore.BLUE + " Buscar producto por Nombre" + Back.RESET)
    print(Fore.MAGENTA + "7." + Fore.BLUE + " Buscar producto por Categoria" + Back.RESET)
    print(Fore.MAGENTA + "8." + Fore.YELLOW + " Reporte stock" + Back.RESET)
    print(Fore.MAGENTA + "9." + Fore.RED + Style.BRIGHT + " Salir" + Back.RESET)

    print(Fore.CYAN + Style.BRIGHT + "═" * 35 + Back.RESET)

def menu():
    while True:
        imprimir_menu()
        eleccion = input("Elija una opcion: ")
        if eleccion.isdigit():
            match eleccion:
                case "1":
                    funciones.agregar_productos()
                case "2":
                    funciones.ver_productos()
                case "3":
                    funciones.actualizar_por_id()
                case "4":
                    funciones.eliminar_producto_por_id()
                case "5":
                    funciones.buscar_producto_por_id()
                case "6":
                    funciones.buscar_producto_por_nombre()
                case "7":
                    funciones.buscar_producto_por_categoria()
                case "8":
                    funciones.reporte_stock()
                case "9":
                    sql.conexion.close()
                    break
                case _:
                    print("Opcion incorrecta")
        else:
            print("Ingrese una opcion valida")
        
menu()