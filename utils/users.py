def mostrar_cantantes(musico):
    print("=" * 50)
    print("📄 LISTADO DE USUARIOS")
    print("=" * 50)
    
    for cantante in musico:
        print(f'🆔 ID: {cantante [0]}')
        print(f'👤Nombre: {cantante[1]}')
        print(f'🎸Instrumento: {cantante[2]}')
        print(f'📱Telefono: {cantante[3]}')
        print(f'📧Email: {cantante [4]}')
        print("-" * 50)
        
    print('✅ Fin del listado')
    
def mostrar_cantante(cantante: dict):
    print("=" * 50)
    print("👤 INFORMACION DEL CANTANTE")
    print("=" * 50)
    
    print(f"🆔 ID: {cantante['id']}")
    print(f"👨‍💼 Nombre: @{cantante['nombre']}")
    print(f"🎸 Instrumento:t {cantante['instrumento']}")
    print(f"📱 Telefono: {cantante['telefono']}")
    print(f"📧 Mail: {cantante['email']}")
    print(f"📅 Creado en: {cantante['created_at']}")
    
    print('=' * 50)
    print("✅ Fin de la información")
    
def mostrar_canciones(cancion):
    print("=" * 50)
    print("📄 LISTADO DE CANCIONES")
    print("=" * 50)
    
    for canciones in cancion:
        print(f'🆔 ID: {canciones[0]}')
        print(f'Nombre: {canciones[1]}')
        print(f'Genero: {canciones[2]}')
        print(f'Tipo: {canciones[3]}')
        print(f'Cantante: {canciones [4]}')
        print("-" * 50)
        
    print('✅ Fin del listado')