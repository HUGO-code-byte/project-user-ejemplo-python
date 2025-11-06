from mysql.connector import Error
from config.db import get_connection
from utils.console import error

'''
¿Por qué repositories/?

Es por el Repository Pattern: una capa cuya única responsabilidad es hablar con la base de datos (SQL).

Qué va acá: funciones que hacen INSERT/SELECT/UPDATE/DELETE a tablas (en tu caso, users).

Qué NO va acá: reglas de negocio, validaciones, hash de contraseñas, impresión por consola. Eso vive en services/ y utils/.
'''

DUPLICATE_ERRNO = 1062  # duplicate entry

def insert_user(handle, name, email, password_hash):
    
    # sql = f"INSERT INTO users (handle, name, email, password_hash) VALUES (\"{handle}\", \"{name}\", \"{email}\", \"{password_hash}\");"
    sql = f'INSERT INTO users (handle, name, email, password_hash) VALUES ("{handle}", "{name}", "{email}", "{password_hash}");'
    
    # instancia de la conexion con la DB
    conn = get_connection()
    cursor = conn.cursor() # cursor 
    try:
        cursor.execute(sql) # ejecutamos la sentencia sql
        conn.commit() # guardamos los cambios
        return cursor.lastrowid # last - ultimo ; row - fila ; id - id
    except Error as e:
        conn.rollback() # deshaga el commit
        print(e)
        # if getattr(e, "errno", None) == DUPLICATE_ERRNO:
        #     if 'users.handle' in str(e):
        #         print('Hay un error de un handle duplicado')
        #     elif 'users.email' in str(e):
        #         print('Hay un error de un email duplicado')
                
    finally:
        cursor.close() # cerramos el cursor
        conn.close() # cerramos la conexion
        
        
        
        '''
        