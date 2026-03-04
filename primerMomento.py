import random 

#creamos el usuario
usuarios_login = {} 
def registrar_usuario(): 
    correo = input("Ingrese correo: ") 
    password = input("Ingrese contraseña: ") 
    usuarios_login[correo] = password 
    print("Usuario registrado con éxito.") 
    
def login_usuario(): 
    intentos = 3 
    while intentos > 0: 
        correo = input("Correo: ") 
        password = input("Contraseña: ") 
        if correo in usuarios_login and usuarios_login[correo] == password: 
            print("Login exitoso") 
            return True 
        else: 
            intentos -= 1 
        print(f"Credenciales incorrectas. Intentos restantes: {intentos}") 
    print("Cuenta bloqueada temporalmente") 
    return False 


usuarios_servicio = [] 
def crear_usuarios_servicio(): 
    for i in range(1, 11): 
        usuario = { "id": i, "nombre": f"Usuario{i}", "documento": f"{i*100}", "estrato": random.randint(1, 6), "consumoEnergetico": [random.randint(50, 300) for _ in range(30)], "estado": random.choice(["ACTIVO", "SUSPENDIDO"]) } 
        usuarios_servicio.append(usuario) 

def mostrar_usuarios(): 
    for j in usuarios_servicio: 
        print(j) 


def ordenar_por_consumo():  
    def total_consumo(usuario): 
        return sum(usuario["consumoEnergetico"]) 
    usuarios_servicio.sort(key=total_consumo) 
    print("Usuarios ordenados por consumo energético:") 
    mostrar_usuarios()


import random
consumos_masivos = [] 

def generar_consumos(): 
    global consumos_masivos
    for _ in range (500):
       aleatorio = random.randint(50, 300)

       consumos_masivos.append(aleatorio)
    print("Se generaron 500 consumos")



def mostrar_consumos(): 
    print("Primeros 20 consumos generados:") 
    print(consumos_masivos[:20])


def menu_principal(): 
    stop = True
    while stop: 
        print("\n--- MENÚ PRINCIPAL ---") 
        print("1. Gestionar usuarios del servicio") 
        print("2. Ver consumos masivos (500 registros)") 
        print("3. Salir") 
        opcion = input("Seleccione opción: ") 
        if opcion == "1": 
            print("1. Mostrar usuarios") 
            print("2. Ordenar por consumo") 
            subopcion = input("Seleccione opción: ") 
            if subopcion == "1": mostrar_usuarios() 
            elif subopcion == "2": 
                ordenar_por_consumo() 
        elif opcion == "2": 
            generar_consumos() 
            mostrar_consumos() 
        elif opcion == "3": 
                print("Saliendo...") 
                stop = False
        else: print("Opción inválida.") 
            
def main(): 
    registrar_usuario() 
    if login_usuario(): 
        crear_usuarios_servicio() 
        menu_principal()
main()