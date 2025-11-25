from Libreria import *


# Menú 
def mostrar_menu():
    """Muestra el menú """
    
    print("Bienvenidos a la LIBRERIA YOTTIZ ")
    
    print ("menú ")
    print ("Opcion 1   Registrar Libro " )
    print ("Opción 2   Mostrar Libro " )
    print ("opción 3   Buscar Libro " )
    print ("opción 4   Actulizar Libro " )
    print ("opción 5   Eliminar Libro " )
    print ("opción 6   Calcular descuento " )
    print ("opción 7   Registro de ventas")


    print ("opción 8   SALIR " )
 

def main():
   
    
    while True:
        try:
            mostrar_menu()
            opcion = input("\nSeleccione una opción: ").strip()
            
            if opcion == "0":
                print("")
                break
            elif opcion == "1":
                registrar_libro()
            elif opcion == "2":
                mostrar_libros()
            elif opcion == "3":
                Buscar_libro()
            elif opcion == "4":
                actualizar_libro()
            elif opcion == "5":
                eliminar_libro()
            elif opcion == "6":
                calcular_des()
            elif opcion == "7":
                registro_venta()
            

            




        
                
        except KeyboardInterrupt:
            print("SE CANCELA ")
            break
        except Exception as e:
            print(" error: {}".format(e))
            print("Ingresa de nuevo la información .")

if __name__ == "__main__":
    main()

