# TPI OE.py- Estudio Jurídico Pérez & Asociados

TPI - Organización Empresarial - TUP a Distancia (UTN)

## Qué hace este proyecto

Es un chatbot simulado que le permite a un cliente de un estudio jurídico
consultar el estado de su expediente sin tener que llamar o ir a la oficina.
El bot busca el número de expediente en una base simulada (un csv) y responde
según el estado en que esté.

Primero armé el proceso en BPMN y después lo programé siguiendo esa misma
lógica (carpeta `/diagramas`).

## Por qué elegí este proceso

En un estudio jurídico es común que los clientes llamen todo el tiempo
preguntando cómo va su causa, y eso le saca tiempo al personal. Con este bot
el cliente se fija solo, sin tener que llamar.

## Tecnología

- Python 3
- CSV como base de datos simulada (`expedientes.csv`)
- Otro CSV (`log_consultas.csv`) que se va llenando solo con cada consulta
- Lo hice para que corra en consola, simulando ser el bot

## Cómo correrlo

1. Descargar el repositorio
2. Tener Python 3 instalado
3. Que `TPI OE.py` y `expedientes.csv` estén en la misma carpeta
4. Ejecutar:

```
python TPI OE.py
```

5. Seguir lo que va pidiendo el bot

## Archivos

- `TPI OE.py` -> el código del bot
- `expedientes.csv` -> base de datos simulada
- `log_consultas.csv` -> se crea solo, registra cada consulta que se hace
- `diagramas/` -> el BPMN (as-is y to-be)
- `documentacion/` -> diccionario de datos, manual de usuario y pruebas de estrés

## Estados del bot

```
INICIO -> PEDIR_DATO -> CONSULTAR_BD -> MOSTRAR_RESULTADO -> PREGUNTAR_OTRA_CONSULTA -> FIN
                                      -> NO_ENCONTRADO ->
```

## Manejo de errores

- Si en vez de un número se pone texto, el bot pide que se reingrese
- Si el expediente no existe, ofrece derivar a un abogado y da un número de ticket
- Acepta variantes de sí/no (s, si, sí, ok, dale), no hace falta escribir exacto

## Autor

Federico Javier Doello
