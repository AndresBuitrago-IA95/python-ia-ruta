Día 1 – Preparación del entorno y control de versiones

Instalé y configuré Git y GitHub.

Creé un repositorio local y lo conecté a GitHub.

Aprendí a usar los comandos básicos:

git init, git status, git add, git commit, git push.

Entendí la importancia del archivo .gitignore.

Realicé mi primer push exitoso a un repositorio remoto.

Comprendí que Git sirve para controlar versiones y cambios, no solo para “subir código”

------------------------------------------------------------------------------------------------

Día 2 – Buenas prácticas y seguridad en GitHub

Aprendí qué son los Personal Access Tokens (PAT) y por qué se usan.

Entendí que nunca se deben guardar tokens o contraseñas en archivos del proyecto.

Conocí el sistema de GitHub Push Protection y cómo bloquea secretos automáticamente.

Aprendí que los secretos permanecen en el historial de commits, aunque se borren del archivo.

Practiqué cómo:

Reescribir historial.

Eliminar commits problemáticos.

Reiniciar un repositorio Git de forma limpia (.git).

Creé un repositorio desde cero con historial limpio y seguro.

Reforcé la mentalidad profesional: priorizar seguridad y soluciones limpias.

----------------------------------------------------------------------------------------------------------

Resumen Día 3 – Python para Agentes de IA
🎯 Objetivo del día

Aprender a usar listas y diccionarios en Python como estructuras clave para construir agentes de IA, entendiendo su rol como memoria y estado interno.

🔹 Listas como memoria del agente

Aprendí que una lista representa la memoria secuencial de un agente.

Se usa para guardar eventos, mensajes o acciones en el orden en que ocurren.

Operaciones clave:

append() para agregar información a la memoria.

Recorridos con for para analizar el historial.

Entendí que la memoria permite al agente saber qué ha pasado antes.

🔹 Diccionarios como estado del agente

Aprendí que un diccionario representa el estado interno y contexto del agente.

Se usa para almacenar:

Estado actual (idle, trabajando, etc.)

Contadores

Configuración

El estado puede cambiar dinámicamente durante la ejecución del agente.

🔹 Construcción de un mini-agente en Python

Construí un agente simple usando:

Listas → memoria

Diccionarios → estado

Funciones → acciones

El agente:

Recibe mensajes

Guarda memoria

Actualiza su estado

Genera respuestas

Agregué un nombre al agente, reforzando la idea de identidad y contexto.

🧠 Aprendizaje clave

Comprendí que los agentes de IA no empiezan con modelos, sino con:

Estructura

Memoria

Estado

Lógica

Lo construido es la base conceptual de frameworks como LangChain o CrewAI.

Empecé a pensar en Python no solo como código, sino como arquitectura de agentes.

---------------------------------------------------------------------------------------------------
📘 Resumen Día 4 – Agente que “piensa” (Ciclo cognitivo)
🎯 Objetivo del día

Construir un agente de IA funcional en Python, entendiendo el ciclo completo:
entrada → memoria → modelo → respuesta → decisión → estado.

🔹 Arquitectura básica de un agente

Aprendí que un agente sigue un ciclo claro:

Entrada del usuario
→ Memoria
→ Modelo (razonamiento)
→ Respuesta
→ Actualización de memoria
→ Cambio de estado


Este ciclo es la base de los agentes usados en empresas.

🔹 Separación de responsabilidades

Implementé funciones con roles claros:

Memoria: lista que guarda el historial de la conversación.

Estado del agente: diccionario con información interna (estado, nombre, contador).

Modelo: función que recibe texto y devuelve texto (simulación de un LLM).

Agente principal: función que coordina todo el flujo.

🔹 Modelo simulado (LLM)

Entendí que un modelo de lenguaje es conceptualmente:

Entrada: texto (prompt)

Salida: texto (respuesta)

Usé un modelo simulado para comprender el flujo antes de conectar un LLM real.

Aprendí que el modelo no controla el agente, solo responde.

🔹 Memoria como contexto

El prompt enviado al modelo se construye usando la memoria completa.

Esto permite que el agente tenga contexto y continuidad.

Comprendí cómo los agentes “recuerdan” conversaciones pasadas.

🔹 Reglas y condiciones terminales

Implementé una condición especial ("salir") que:

Cambia el estado a "finalizado"

Devuelve el mensaje "Conversación terminada"

Detiene el ciclo del agente con return

Aprendí que las reglas deben ejecutarse antes del modelo.

🧠 Aprendizajes clave

Un agente no es solo un chatbot, es un sistema con control de flujo.

El return es crítico para detener el razonamiento del agente.

Las condiciones de salida y seguridad (guard rails) son esenciales en producción.

La lógica del agente es tan importante como el modelo.