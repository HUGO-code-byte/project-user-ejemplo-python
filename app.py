from repositories.users_repo import get_user, insert_canciones, insert_cantante
from utils.console import error, success, title, warn
from utils.users import mostrar_cantantes, mostrar_canciones

def menu_principal():
    print(title("\n=== MENÚ PRINCIPAL ==="))
    print("1) Nuevo Músico")
    print("2) Agregar Canciones")
    print("3) Mostrar Canciones")
    print("4) Modificar Canciones")
    print("5) Eliminar Canciones")
    print("6) Agregar al Archivo")
    
    print("0) Salir")
    
def main():

    while True:
        menu_principal()
        op = input("Elegí una opción: ").strip()
        if op == "1":
            nombre = input("Nombre y Apellido: ")
            instrumento   = input("Instrumento: ")
            telefono  = input("telefono: ")
            mail  = input("Mail: ")
            
            try:        
                user_id = insert_cantante (nombre, instrumento, telefono, mail)
                
                if (user_id): print( success('CANTANTE CREADO CORRECTAMENTE') )
                
            except Exception as e:
                print(error(f"Error inesperado: {e}"))
       
        elif op == "2":
            nombre = input("Introduzca el nombre de la cancion: ")
            genero   = input("Introduzca el género: ")
            tipo  = input("Introduzca el tipo: ")
            id_cantante = input('Introduzca el Id del cantante: ')
            
            try:   
                user_id = insert_canciones(nombre, genero, tipo, id_cantante)
                
                if (user_id): print( success('CANTANTE CREADO CORRECTAMENTE') )
                
            except Exception as e:
                print(error(f"Error inesperado: {e}"))
        
        elif op == "3":
            canciones = get_user()
            mostrar_canciones(canciones)
        
                       
        elif op == "0":
            break
        else:
            print(warn("Opción inválida."))

if __name__ == "__main__":
    main()
    
    
   ''' 
    
    def modificar_cancion():
    """Modifica los datos de una canción existente"""
    try:
        id_cancion = input("Introduzca el ID de la canción a modificar: ")
        
        print("\n¿Qué desea modificar?")
        print("1) Nombre")
        print("2) Género")
        print("3) Tipo")
        print("4) Todos los datos")
        
        opcion = input("Elegí una opción: ").strip()
        
        if opcion == "1":
            nombre = input("Nuevo nombre: ")
            update_cancion(id_cancion, nombre=nombre)
            print(success("Nombre actualizado correctamente"))
            
        elif opcion == "2":
            genero = input("Nuevo género: ")
            update_cancion(id_cancion, genero=genero)
            print(success("Género actualizado correctamente"))
            
        elif opcion == "3":
            tipo = input("Nuevo tipo: ")
            update_cancion(id_cancion, tipo=tipo)
            print(success("Tipo actualizado correctamente"))
            
        elif opcion == "4":
            nombre = input("Nuevo nombre: ")
            genero = input("Nuevo género: ")
            tipo = input("Nuevo tipo: ")
            update_cancion(id_cancion, nombre=nombre, genero=genero, tipo=tipo)
            print(success("Canción actualizada correctamente"))
        else:
            print(warn("Opción inválida"))
            
    except Exception as e:
        print(error(f"Error al modificar: {e}"))


def eliminar_cancion():
    """Elimina una canción existente"""
    try:
        id_cancion = input("Introduzca el ID de la canción a eliminar: ")
        
        confirmacion = input("¿Está seguro de que desea eliminar esta canción? (s/n): ").strip().lower()
        
        if confirmacion == "s":
            delete_cancion(id_cancion)
            print(success("Canción eliminada correctamente"))
        else:
            print(warn("Operación cancelada"))
            
    except Exception as e:
        print(error(f"Error al eliminar: {e}"))
        '''
        
from repositories.users_repo import get_user, insert_canciones, insert_cantante, update_cancion, delete_cancion
from utils.console import error, success, title, warn
from utils.users import mostrar_cantantes, mostrar_canciones

def menu_principal():
    print(title("\n=== MENÚ PRINCIPAL ==="))
    print("1) Nuevo Músico")
    print("2) Agregar Canciones")
    print("3) Mostrar Canciones")
    print("4) Modificar Canciones")
    print("5) Eliminar Canciones")
    print("6) Agregar al Archivo")
    
    print("0) Salir")
    
def main():

    while True:
        menu_principal()
        op = input("Elegí una opción: ").strip()
        if op == "1":
            nombre = input("Nombre y Apellido: ")
            instrumento   = input("Instrumento: ")
            telefono  = input("telefono: ")
            mail  = input("Mail: ")
            
            try:        
                user_id = insert_cantante (nombre, instrumento, telefono, mail)
                
                if (user_id): print( success('CANTANTE CREADO CORRECTAMENTE') )
                
            except Exception as e:
                print(error(f"Error inesperado: {e}"))
       
        elif op == "2":
            nombre = input("Introduzca el nombre de la cancion: ")
            genero   = input("Introduzca el género: ")
            tipo  = input("Introduzca el tipo: ")
            id_cantante = input('Introduzca el Id del cantante: ')
            
            try:   
                user_id = insert_canciones(nombre, genero, tipo, id_cantante)
                
                if (user_id): print( success('CANCION CREADA CORRECTAMENTE') )
                
            except Exception as e:
                print(error(f"Error inesperado: {e}"))
        
        elif op == "3":
            canciones = get_user()
            mostrar_canciones(canciones)
        
        elif op == "4":
            def modificar_cancion():
                """Modifica los datos de una canción existente"""
                try:
                    id_cancion = input("Introduzca el ID de la canción a modificar: ")
                    
                    print("\n¿Qué desea modificar?")
                    print("1) Nombre")
                    print("2) Género")
                    print("3) Tipo")
                    print("4) Todos los datos")
                    
                    opcion = input("Elegí una opción: ").strip()
                    
                    if opcion == "1":
                        nombre = input("Nuevo nombre: ")
                        update_cancion(id_cancion, nombre=nombre)
                        print(success("Nombre actualizado correctamente"))
                        
                    elif opcion == "2":
                        genero = input("Nuevo género: ")
                        update_cancion(id_cancion, genero=genero)
                        print(success("Género actualizado correctamente"))
                        
                    elif opcion == "3":
                        tipo = input("Nuevo tipo: ")
                        update_cancion(id_cancion, tipo=tipo)
                        print(success("Tipo actualizado correctamente"))
                        
                    elif opcion == "4":
                        nombre = input("Nuevo nombre: ")
                        genero = input("Nuevo género: ")
                        tipo = input("Nuevo tipo: ")
                        update_cancion(id_cancion, nombre=nombre, genero=genero, tipo=tipo)
                        print(success("Canción actualizada correctamente"))
                    else:
                        print(warn("Opción inválida"))
                        
                except Exception as e:
                    print(error(f"Error al modificar: {e}"))
            
            modificar_cancion()

        elif op == "5":
            def eliminar_cancion():
                """Elimina una canción existente"""
                try:
                    id_cancion = input("Introduzca el ID de la canción a eliminar: ")
                    
                    confirmacion = input("¿Está seguro de que desea eliminar esta canción? (s/n): ").strip().lower()
                    
                    if confirmacion == "s":
                        delete_cancion(id_cancion)
                        print(success("Canción eliminada correctamente"))
                    else:
                        print(warn("Operación cancelada"))
                        
                except Exception as e:
                    print(error(f"Error al eliminar: {e}"))
            
            eliminar_cancion()

        elif op == "6":
            print("Función Agregar al Archivo no implementada.")

        elif op == "0":
            break
        else:
            print(warn("Opción inválida."))

if __name__ == "__main__":
    main()        
    
    
    '''
    elif op == "4":
    modificar_cancion()

elif op == "5":
    eliminar_cancion()
    '''
    
    
    
    