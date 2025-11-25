
import datetime


inventario = {}
ventas = []

lista_imventario_libros = [inventario]

def registrar_libro():
    """Registra Libro en el inventario"""
    try:
        print(" Registar Libro ")
        id_libro = int(input("Ingrese ID del Libro: "))
        
        if id_libro in inventario:
            print("Error: ID del Libro ya existe!")
            return
        
        nombre = input("Nombre del Libro: ").strip()
        autor = input("Autor del libro: ").strip()
        categoria = input("Categoria del libro: ").strip()
        precio = float(input("Precio del libro: "))
        stock = int(input("Cantidad de libros en stock: "))
        
        
        if precio < 0 or stock < 0:
            print("Error: ingreso numeros negativos")
            return
        
        inventario[id_libro] = {
            "id": id_libro,
            "nombre": nombre,
            "autor": autor,
            "categoria": categoria,
            "precio": precio,
            "stock": stock,
            
        }


        print("Libro '{}' registrado!".format(nombre))
        
    except ValueError:
        print("Error: información no valida, ingrese de nuevo.")
    except Exception as e:
        print("Error: {}".format(e))


def mostrar_libros():
    """Lista de libros del inventario"""
    print("\n Lista de libros   ")
    if not inventario:
        print("No hay libros en inventario.")
        return
    
    for Libros in inventario.values():
                      
        print(f"id {Libros['id']}  | nombre {Libros['nombre']}  | autor {Libros['autor']}  | categoria {Libros['categoria']}  | precio {Libros['precio']}  | stock {Libros['stock']}") 

def Buscar_libro():
    """Consulta libro por ID"""
    try:
        print("\n  Consultar libro ")
        id_libro = int(input("Ingrese ID del libro: "))
        
        if id_libro in inventario:
            libro = inventario[id_libro]
            
            print(f"id  {libro ['id']} | nombre  {libro ['nombre']} | autor { libro [ 'autor']} | categoria { libro [ 'categoria']} | precio { libro [ 'precio']} | stock { libro ['stock']}") 

      
        else:
            print("Error: libro no encontrado")
            
    except ValueError:
        print("Error: Información  no valida, Ingrese de nuevo.")
    except Exception as e:
        print("Error: {}".format(e))

def actualizar_libro():
    """Actualiza un libro existente"""
    try:
        print("\n  ACTUALIZAR LIBRO   ")
        id_libro = int(input("Ingrese el ID del libro a actualizar: "))
        
        if id_libro not in inventario:
            print("Error: Libro no encontrado!")
            return
        
        Libro = inventario[id_libro]
        print("\nLibro actual: {}".format(Libro['nombre']))
        
        print("\nIngrese nuevos valores (presione Enter para mantener el valor actual)):")
        nombre = input("nombre [{}]: ".format(Libro['nombre'])).strip()
        autor = input("autor [{}]: ".format(Libro['autor'])).strip()
        categoria = input("categoria [{}]: ".format(Libro['categoria'])).strip()
        precio = input("precio [${}]: ".format(Libro['precio'])).strip()
        stock = input("Stock [{}]: ".format(Libro['stock'])).strip()
        
        
        if nombre:
            Libro['nombre'] = nombre
        if autor:
            Libro['autor'] = autor
        if categoria:
            Libro['categoria'] = categoria
        if precio:
            Libro['precio'] = float(precio)
        if stock:
            Libro['stock'] = int(stock)
       
        
        print("Libro actualizado !")
        
    except ValueError:
        print("Error: informaciín no valida, ingrese de nuevo.")
    except Exception as e:
        print("Error: {}".format(e))
            

def eliminar_libro():
    """Elimina un libro """
    try:
        print("\n Eliminar producto  ")
        id_libro = int(input("Ingrese ID del libro a eliminar: "))
        
        if id_libro in inventario:
            nombre = inventario[id_libro]['nombre']
            confirmar = input("Se '{}'? (s/n): ".format(nombre)).strip().lower()
            if confirmar == 's':
                del inventario[id_libro]
                print("Libro '{}' eliminado con exito!".format(nombre))
            else:
                print("cancelar.")
        else:
            print("Error: no encontrado!")
            
    except ValueError:
        print("Error: Informaciín invalida, ingrese de nuevo.")
    except Exception as e:
        print("Error: {}".format(e))

def calcular_des(tipo_cliente, precio_total):
    """Calcula el descuento según el tipo de cliente"""
    descuentos = {
        "exporadico": 0.2,
        "recurente": 0.10,
        "cliente fijo": 0.18
    }
    
    descuento_porcentaje = descuentos.get(tipo_cliente.lower(), 0.2)
    return precio_total * descuento_porcentaje

def registro_venta():
    """Registra una nueva venta"""
    try:
        print("\n Registrar venta de libro")
        
        if not inventario:
            print("Error: libro sin inventario!")
            return
        
        mostrar_libros()
        id_libro = int(input("\nIngrese el ID del libro: "))
        
        if id_libro not in inventario:
            print("Error: Libro no encontrado!")
            return
        
        libro = inventario[id_libro]
        cantidad = int(input("Ingrese la cantidad disponible: {}): ".format(libro['stock'])))
        
        if cantidad <= 0:
            print("Error: la cantidad debe ser mayor a 0!")
            return
        
        if cantidad > libro['stock']:
            print("Error: no hay stock!")
            return
        
        cliente = input("Ingrese el nombre del cliente: ").strip()
        if not cliente:
            print("Error: nombre no puede estar vacio!")
            return
        
        print("\nCliente exporadico: recurente, cliente fijo")
        tipo_cliente = input("Ingrese el tipo cliente: ").strip().lower()
        
        if tipo_cliente not in ["exporadico", "recurente", "Cliente fijo"]:
            print("Error: Cliente invalido 'exporadico'.")
            tipo_cliente = "exporadico"
        
     
        
    except ValueError:
        print("Error: Información no validad, ingrese de nuevo.")
    except Exception as e:
        print("Error: {}".format(e))

    

