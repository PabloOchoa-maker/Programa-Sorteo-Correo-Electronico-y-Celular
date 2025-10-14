import smtplib
import ssl
import json
import random
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import os
import pywhatkit as pwk

# -------------------------
# CONFIGURACIÓN
# -------------------------
EMAIL_REMITENTE = "correoelectronico"  
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 465
CONTRASEÑA = "1234 5678 9012 1234"  

ARCHIVO_NUMEROS = "numeros_usados.json"
ARCHIVO_RESULTADOS = "resultados.json"  
RANGO_MIN = 1
RANGO_MAX = 1000

# -------------------------
# FUNCIONES
# -------------------------
def cargar_numeros_usados():
    if os.path.exists(ARCHIVO_NUMEROS):
        try:
            with open(ARCHIVO_NUMEROS, "r") as f:
                contenido = f.read().strip()
                if not contenido:
                    return set()
                return set(json.loads(contenido))
        except json.JSONDecodeError:
            return set()
    return set()

def guardar_numeros_usados(numeros_usados):
    with open(ARCHIVO_NUMEROS, "w") as f:
        json.dump(list(numeros_usados), f)

def guardar_resultados(metodo, destino, numeros):
    data = []
    if os.path.exists(ARCHIVO_RESULTADOS):
        try:
            with open(ARCHIVO_RESULTADOS, "r") as f:
                data = json.load(f)
        except json.JSONDecodeError:
            data = []
    
    # Agregar nuevo registro
    data.append({
        "metodo": metodo,  # "email" o "whatsapp"
        "destino": destino,  # correo o número de tel
        "numeros": numeros
    })

    # Guardar en archivo
    with open(ARCHIVO_RESULTADOS, "w") as f:
        json.dump(data, f, indent=4)

def generar_numeros(cantidad, numeros_usados):
    disponibles = set(range(RANGO_MIN, RANGO_MAX + 1)) - numeros_usados
    if len(disponibles) < cantidad:
        raise ValueError("No quedan suficientes números disponibles.")
    nuevos = random.sample(list(disponibles), cantidad)
    return nuevos

def enviar_correo(destinatario, numeros):
    msg = MIMEMultipart("alternative")
    msg["Subject"] = "Proyectos IR #1 - Números Asignados"
    msg["From"] = EMAIL_REMITENTE
    msg["To"] = destinatario

    html = f"""
    <html>
        <body style="font-family: Arial, sans-serif; text-align: center;">
            <h2 style="font-weight: bold; font-size: 22px; margin-bottom: 10px;">
                Te saludamos desde Proyectos IR:
            </h2>
            <img src="https://i.imgur.com/vBhr6PQ.jpeg" alt="Logo Corporación" width="250">
            <h2>🎉 ¡Has recibido tus números del sorteo!</h2>
            <p>Estos son tus números asignados:</p>
            <h3 style="color: green;">{", ".join([str(n) for n in numeros])}</h3>
            <p>¡Mucha suerte! 🍀</p>
        </body>
    </html>
    """
    msg.attach(MIMEText(html, "html"))

    contexto = ssl.create_default_context()
    with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, context=contexto) as server:
        server.login(EMAIL_REMITENTE, CONTRASEÑA)
        server.sendmail(EMAIL_REMITENTE, destinatario, msg.as_string())

    print(f"✅ Correo enviado a {destinatario} con números: {numeros}")
    guardar_resultados("email", destinatario, numeros)

def enviar_whatsapp(numero, numeros):
    mensaje = f"🎉 Proyectos IR - ¡Has recibido tus números del sorteo!\n\n" \
              f"Estos son tus números asignados:\n👉 {', '.join([str(n) for n in numeros])}\n\n" \
              "¡Mucha suerte! 🍀"

    pwk.sendwhatmsg_instantly(numero, mensaje, wait_time=15, tab_close=True)
    print(f"✅ WhatsApp enviado a {numero} con números: {numeros}")
    guardar_resultados("whatsapp", numero, numeros)

# -------------------------
# PROGRAMA PRINCIPAL
# -------------------------
if __name__ == "__main__":
    opcion = input("¿Deseas enviar por (1) Email o (2) WhatsApp?: ")

    cantidad = int(input("¿Cuántos números deseas enviar?: "))

    numeros_usados = cargar_numeros_usados()
    nuevos_numeros = generar_numeros(cantidad, numeros_usados)

    if opcion == "1":
        destinatario = input("Ingrese el correo del destinatario: ")
        enviar_correo(destinatario, nuevos_numeros)
    elif opcion == "2":
        numero = input("Ingrese el número de WhatsApp con código de país (ej: +593987654321): ")
        enviar_whatsapp(numero, nuevos_numeros)
    else:
        print("❌ Opción no válida.")
        exit()

    numeros_usados.update(nuevos_numeros)
    guardar_numeros_usados(numeros_usados)
