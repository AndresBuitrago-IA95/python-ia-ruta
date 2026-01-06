def saludar(nombre: str) -> str:
    return f"Hola {nombre}, bienvenido al sistema."


def despedir(nombre: str) -> str:
    return f"Hasta luego {nombre}, vuelve pronto."

def crear_saludos(nombres: list[str]) -> list[str]:
    saludos = []
    
    for nombre in nombres:
        saludo = f'Hola {nombre}, bienvenido al sistema.'
        saludos.append(saludo)
        
    return saludos