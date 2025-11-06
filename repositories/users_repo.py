from mysql.connector import Error
from config.db import get_connection
from utils.console import error


DUPLICATE_ERRNO = 1062  # duplicate entry

def insert_cantante(nombre, instrumento, telefono, email):
    
    sql = f'INSERT INTO cantante (nombre, instrumento, telefono, email) VALUES ("{nombre}", "{instrumento}", "{telefono}", "{email}");'
    print(sql)
    
    # instancia de la conexion con la DB
    conn = get_connection()
    cursor = conn.cursor() # cursor 
    try:
        cursor.execute(sql) # ejecutamos la sentencia sql
        conn.commit() # guardamos los cambios
        return cursor.lastrowid # last - ultimo ; row - fila ; id - id
    except Error as e:
        conn.rollback() # deshaga el commit
        # print(e)
        error_str = str(e)
        # print(error_str)
        if 'cantante.email' in error_str:
            raise ValueError('Ya existe un Email registrado')
                        
    finally:
        cursor.close() # cerramos el cursor
        conn.close() # cerramos la conexion
    
def get_user():
    sql = f'SELECT * FROM canciones;'
    #instanccia de la conexion con la DB
    conn = get_connection()
    cursor = conn.cursor() #cursor
    try: 
        cursor.execute(sql) #ejecutamos la sentencia sql
        usuarios = cursor.fetchall()
        return usuarios
    except Error as e:
        print(e)
    finally:
        cursor.close() # cerramos el cursor
        conn.close() #cerramos la conección
        

def insert_canciones(nombre, genero, tipo, id_cantante):
    
    sql = f'INSERT INTO canciones (nombre, genero, tipo, id_cantante) VALUES ("{nombre}", "{genero}", "{tipo}", "{id_cantante}");'
    print(sql)
    
    # instancia de la conexion con la DB
    conn = get_connection()
    cursor = conn.cursor() # cursor 
    try:
        cursor.execute(sql) # ejecutamos la sentencia sql
        conn.commit() # guardamos los cambios
        return cursor.lastrowid # last - ultimo ; row - fila ; id - id
    except Error as e:
        conn.rollback() # deshaga el commit
        # print(e)
        error_str = str(e)
        # print(error_str)
        if 'canciones.nombre' in error_str:
            raise ValueError('Ésta cancion ya existe')
    
    finally:
        cursor.close() # cerramos el cursor
        conn.close() # cerramos la conexion
        
        
        
        '''
        def update_cancion(id_cancion, nombre=None, genero=None, tipo=None):
    """Actualiza los datos de una canción"""
    # Implementa según tu base de datos
    pass

def delete_cancion(id_cancion):
    """Elimina una canción"""
    # Implementa según tu base de datos
    pass
    
        '''
        