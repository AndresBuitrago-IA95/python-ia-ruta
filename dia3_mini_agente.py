# Mini agente con memoria y estado

memoria = []
agente = {
    "nombre": "BuicanIA",
    "estado": "idle",
    "respuestas": 0
}

def responder(mensaje):
    memoria.append(mensaje)
    agente["estado"] = "respondiendo"
    agente["respuestas"] += 1
    return f"Agente respondió a: {mensaje}"

print(responder("Hola"))
print(responder("Necesito ayuda"))

print("\nMemoria:", memoria)
print("Estado del agente:", agente)
    