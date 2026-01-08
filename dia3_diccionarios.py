# Diccionario = estado interno del agente

agente = {
    "nombre": "AgenteIA",
    "estado": "idle",
    "tareas_pendientes": 3
}

print("Estado inicial:", agente)

# Cambiar estado
agente["estado"] = "trabajando"
agente["tareas_pendientes"] -= 1

print("Estado actualizado:", agente)
