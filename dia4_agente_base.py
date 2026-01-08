# Agente base con memoria y estado

memoria = []

agente = {
    "nombre": "AgenteIA",
    "estado": "idle",
    "mensajes": 0
}

def agregar_memoria(texto):
    memoria.append(texto)

def cambiar_estado(nuevo_estado):
    agente["estado"] = nuevo_estado

def modelo_simulado(prompt):
    """
    Simula un LLM.
    En la vida real, aquí se llamaría a OpenAI, Claude, etc.
    """
    if "ayuda" in prompt.lower():
        return "Claro, dime en qué puedo ayudarte."
    elif "hola" in prompt.lower():
        return "Hola, ¿cómo puedo asistirte?" 
    else:
        return "Continua"

def responder(mensaje_usuario):
    
    if mensaje_usuario.lower() == "salir":
        cambiar_estado("finalizado")
        agregar_memoria("Usuario: salir")
        agregar_memoria(f"{agente['nombre']}: Conversación terminada")
        return "Conversación terminada"
    cambiar_estado("pensando")
    
    agregar_memoria(f"Usuario: {mensaje_usuario}")

    # El prompt incluye memoria
    prompt = "\n".join(memoria)

    respuesta = modelo_simulado(prompt)

    agregar_memoria(f"{agente['nombre']}: {respuesta}")

    agente["mensajes"] += 1
    cambiar_estado("idle")
    
    

    return respuesta


print(responder("Hola"))
print(responder("Necesito ayuda con un problema"))
print(responder("salir"))
print("\nMemoria del agente:")
for m in memoria:
    print(m)

print("\nEstado final:", agente)
# Agente base con memoria y estado