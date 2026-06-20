import csv
import os
import random
from datetime import datetime
 
# Aseguramos que el csv se busque siempre al lado del script,
# sin importar desde que carpeta se lo ejecute
CARPETA_SCRIPT = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_EXPEDIENTES = os.path.join(CARPETA_SCRIPT, "expedientes.csv")
ARCHIVO_LOG = os.path.join(CARPETA_SCRIPT, "log_consultas.csv")
 
 
# Carga los expedientes desde el csv que simula la base de datos del estudio
def cargar_expedientes():
    expedientes = []
    with open(ARCHIVO_EXPEDIENTES, mode="r", encoding="utf-8") as archivo:
        lector = csv.DictReader(archivo)
        for fila in lector:
            expedientes.append(fila)
    return expedientes
 
 
# Busca un expediente por numero dentro de la lista cargada
def buscar_expediente(expedientes, numero):
    for exp in expedientes:
        if exp["numero"] == numero:
            return exp
    return None
 
 
# Devuelve el mensaje que el bot le muestra al cliente segun el estado del expediente
def mensaje_segun_estado(expediente):
    estado = expediente["estado"]
    cliente = expediente["cliente"]
    numero = expediente["numero"]
 
    if estado == "En tramite":
        return f"Hola {cliente}, su expediente N° {numero} se encuentra EN TRAMITE. Todavia no hay novedades, le recomendamos volver a consultar en unos dias."
    elif estado == "Resuelto":
        return f"Hola {cliente}, su expediente N° {numero} ya fue RESUELTO. Puede acercarse al estudio a retirar la documentacion."
    elif estado == "Pendiente de documentacion":
        return f"Hola {cliente}, su expediente N° {numero} esta PENDIENTE DE DOCUMENTACION. Comuniquese con el estudio para saber que falta presentar."
    else:
        return f"Su expediente se encuentra en estado: {estado}"
 
 
# Genera un numero de ticket simulado para las derivaciones a un abogado
def generar_numero_ticket():
    return f"TKT-{random.randint(100000, 999999)}"
 
 
# Registra cada consulta en un csv de log, para tener evidencia de las pruebas
def registrar_log(numero_consultado, resultado):
    existe = os.path.isfile(ARCHIVO_LOG)
    with open(ARCHIVO_LOG, mode="a", encoding="utf-8", newline="") as archivo:
        escritor = csv.writer(archivo)
        if not existe:
            escritor.writerow(["fecha_hora", "numero_consultado", "resultado"])
        fecha_hora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        escritor.writerow([fecha_hora, numero_consultado, resultado])
 
 
# Camino infeliz: acepta variantes comunes de si/no, no solo "si" exacto
def es_respuesta_afirmativa(texto):
    return texto.lower().strip() in ["si", "sí", "s", "ok", "dale"]
 
 
# Camino infeliz: valida que lo que escribio el usuario sea un numero
def pedir_numero_expediente():
    while True:
        dato = input("Bot: Por favor ingrese su numero de expediente: ")
        if dato.isdigit():
            return dato
        else:
            print("Bot: Eso no parece un numero de expediente valido. Solo se aceptan numeros, intente nuevamente.")
 
 
def main():
    expedientes = cargar_expedientes()
    estado_actual = "INICIO"  # variable que simula la maquina de estados del bot
    numero = None
    expediente = None
 
    print("===========================================")
    print(" ESTUDIO JURIDICO PEREZ & ASOCIADOS - BOT")
    print("===========================================")
    print("Bot: Bienvenido/a. Con este bot puede consultar el estado de su expediente.")
 
    while estado_actual != "FIN":
 
        if estado_actual == "INICIO":
            estado_actual = "PEDIR_DATO"
 
        elif estado_actual == "PEDIR_DATO":
            numero = pedir_numero_expediente()
            estado_actual = "CONSULTAR_BD"
 
        elif estado_actual == "CONSULTAR_BD":
            expediente = buscar_expediente(expedientes, numero)
            if expediente is None:
                estado_actual = "NO_ENCONTRADO"
            else:
                estado_actual = "MOSTRAR_RESULTADO"
 
        elif estado_actual == "MOSTRAR_RESULTADO":
            print("Bot:", mensaje_segun_estado(expediente))
            registrar_log(numero, expediente["estado"])
            estado_actual = "PREGUNTAR_OTRA_CONSULTA"
 
        elif estado_actual == "NO_ENCONTRADO":
            print(f"Bot: No se encontro ningun expediente con el numero {numero}.")
            respuesta = input("Bot: ¿Desea que lo derivemos a un abogado del estudio? (si/no): ")
            if es_respuesta_afirmativa(respuesta):
                ticket = generar_numero_ticket()
                print(f"Bot: Listo, lo derivamos. Su numero de ticket es {ticket}. Un abogado se va a comunicar al telefono registrado.")
                registrar_log(numero, f"No encontrado - derivado ({ticket})")
            else:
                print("Bot: De acuerdo, puede volver a intentarlo cuando quiera.")
                registrar_log(numero, "No encontrado - sin derivar")
            estado_actual = "PREGUNTAR_OTRA_CONSULTA"
 
        elif estado_actual == "PREGUNTAR_OTRA_CONSULTA":
            otra = input("Bot: ¿Desea realizar otra consulta? (si/no): ")
            if es_respuesta_afirmativa(otra):
                estado_actual = "PEDIR_DATO"
            else:
                estado_actual = "FIN"
 
    print("Bot: Gracias por comunicarse con el Estudio Juridico Perez & Asociados. ¡Hasta pronto!")
 
 
if __name__ == "__main__":
    main()