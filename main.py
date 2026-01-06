from funciones import saludar, despedir, crear_saludos

def main():
#     nombre = input("Ingresa tu nombre: ")
#     print(saludar(nombre))
#     print(despedir(nombre))
    lista = ["Ana", "Luis", "Carlos"]
    resultado = crear_saludos(lista)

    for saludo in resultado:
        print(saludo)

if __name__ == "__main__":
    main()
