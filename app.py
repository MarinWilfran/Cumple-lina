import streamlit as st
import time
from datetime import datetime

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(page_title="Cumpleaños Especial 🎂", layout="centered")

# --- VARIABLES DE SESIÓN ---
if "adivinanzas_resueltas" not in st.session_state:
    st.session_state.adivinanzas_resueltas = False
if "mostrar_login" not in st.session_state:
    st.session_state.mostrar_login = False
if "logueado" not in st.session_state:
    st.session_state.logueado = False
if "preguntas_respondidas" not in st.session_state:
    st.session_state.preguntas_respondidas = False
if "frases_mostradas" not in st.session_state:
    st.session_state.frases_mostradas = False

# --- CREDENCIALES ---
USUARIO = "linafeliz"
PASSWORD = "felizcumpleaños"

st.title("🎂 ¡Bienvenida al Juego de Cumpleaños! 🎉")

# ==================================================
# 1. PANEL DE LOGIN
# ==================================================
if not st.session_state.logueado:
    st.subheader("🔑 Panel de acceso")
    usuario = st.text_input("👤 Usuario")
    contrasena = st.text_input("🔒 Contraseña", type="password")

    st.markdown("### ✨ Responde para poder entrar")
    if st.button("🧩 Abrir Adivinanzas"):
        st.session_state.mostrar_login = True

    # ==================================================
    # 2. ADIVINANZAS
    # ==================================================
    if st.session_state.mostrar_login and not st.session_state.adivinanzas_resueltas:
        st.subheader("Resuelve estas adivinanzas mágicas:")

        r1 = st.text_input("1️⃣ Soy redonda y dulce, me ponen velas encima, ¿qué soy?")
        r2 = st.text_input("2️⃣ Vuelo sin alas, silbo sin boca, ¿qué soy?")
        r3 = st.text_input("3️⃣ Me rompen al darme, pero no me duele, ¿qué soy?")

        if (
            r1.lower().strip() == "torta"
            and r2.lower().strip() == "viento"
            and r3.lower().strip() == "huevo"
        ):
            st.success("🎉 ¡Muy bien! Has resuelto todas las adivinanzas.")
            st.session_state.adivinanzas_resueltas = True
            st.balloons()

    # ==================================================
    # 3. MOSTRAR CREDENCIALES
    # ==================================================
    if st.session_state.adivinanzas_resueltas:
        st.markdown("### 🔓 Aquí están tus credenciales secretas")
        st.code(f"Usuario: {USUARIO}\nContraseña: {PASSWORD}")

    # ==================================================
    # 4. VALIDAR LOGIN
    # ==================================================
    if usuario == USUARIO and contrasena == PASSWORD:
        st.session_state.logueado = True
        st.success("✅ ¡Has iniciado sesión con éxito!")
        st.snow()
        time.sleep(1.5)

# ==================================================
# 5. CONTENIDO DESPUÉS DE LOGIN
# ==================================================
if st.session_state.logueado:
    # --- POEMA ---
    st.markdown("## 💖 Un Poema Especial para Ti")
    st.write("""
    Cuando vayan mal las cosas como a veces suelen ir,  
    cuando ofrezca tu camino solo cuestas que subir,  
    cuando tengas poco haber, pero mucho que pagar,  
    y precises sonreír aun teniendo que llorar.  

    Cuando ya el dolor te agobie y no puedas ya sufrir,  
    descansar acaso debes, ¡pero nunca desistir!  
    Tras las sombras de la duda ya plateadas, ya sombrías,  
    puede bien surgir el triunfo, no el fracaso que temías,  

    y no es dable a tu ignorancia figurarse cuan cercano  
    puede estar el bien que anhelas y que juzgas tan lejano.  
    Lucha, pues, ¡por más que tengas en la brega que sufrir!  
    Cuando todo esté peor, más debemos insistir!  
    """)

    st.divider()

    # --- PREGUNTAS MÁGICAS ---
    st.subheader("💭 Responde estas preguntas mágicas:")

    poder = st.text_input("⚡ ¿Qué super poder tendrías en tu día de cumpleaños?")
    comida = st.text_input("🍽️ ¿Cuál sería la comida más sabrosa que te gustaría comer?")
    regalos = st.text_area("🎁 Escribe tus regalos deseados separados por comas")
    deseo = st.text_input("🌠 ¿Cuál es tu mayor deseo de cumpleaños?")

    if poder and comida and regalos and deseo and not st.session_state.preguntas_respondidas:
        st.success("🌟 Gracias por compartir tus sueños, que todo se haga realidad 💖")
        st.session_state.preguntas_respondidas = True
        st.balloons()

    if st.session_state.preguntas_respondidas:
        st.divider()

        # --- MENSAJE EMOTIVO ---
        st.markdown("## 🌹 Mensaje para ti")
        st.write("""
        Lina, cada respuesta que diste hoy me llena de alegría.  
        Eres única, especial y mereces que cada deseo se cumpla.  
        Gracias por existir y por llenar el mundo de amor ✨  

        Espero poder llenar de felicidad tu vida, tu alma  
        y por supuesto, ¡tu cumpleaños! 🎂  
        """)

        st.divider()

        # --- FRASES DE REVELACIÓN ---
        st.subheader("✨ Revelando la cuenta regresiva...")
        placeholder_intro = st.empty()

        frases = [
            "🔮 Preparando la magia...",
            "🌟 Ajustando las estrellas...",
            "🎶 Escuchando los latidos del tiempo...",
            "🎁 Abriendo tu sorpresa..."
        ]

        if not st.session_state.frases_mostradas:
            for f in frases:
                placeholder_intro.markdown(f"## {f}")
                time.sleep(1.5)
            placeholder_intro.empty()
            st.session_state.frases_mostradas = True

        # --- CUENTA REGRESIVA ---
        st.subheader("⏳ Cuenta regresiva para tu cumpleaños 🎉")
        placeholder_countdown = st.empty()

        fecha_evento = datetime(2025, 10, 2, 0, 1, 0)

        while True:
            ahora = datetime.now()
            faltante = fecha_evento - ahora

            if faltante.total_seconds() <= 0:
                placeholder_countdown.markdown("## 🎉 ¡Feliz cumpleaños, Lina! 🥳🎂")
                st.balloons()
                break

            dias = faltante.days
            horas, resto = divmod(faltante.seconds, 3600)
            minutos, segundos = divmod(resto, 60)

            placeholder_countdown.metric(
                label="Tiempo restante",
                value=f"{dias} días {horas:02d}:{minutos:02d}:{segundos:02d}"
            )

            time.sleep(1)
