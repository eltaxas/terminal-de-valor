import streamlit as st

# Configuración profesional de la página
st.set_page_config(page_title="Terminal de Valor Élite", page_icon="⚖️", layout="wide")

st.title("⚖️ Terminal de Valor: Fútbol, Tenis y Más")
st.sidebar.header("⚙️ Configuración del Mercado")

# Selector de tipo de mercado en el sidebar
categoria = st.sidebar.selectbox(
    "Tipo de Mercado:",
    ["Fútbol (1X2)", "Over / Under (Goles/Puntos)", "Hándicap Asiático", "Tenis / NBA / Otros (2 opciones)"]
)

# Definir etiquetas según mercado
if categoria == "Fútbol (1X2)":
    labels = ["Local (1)", "Empate (X)", "Visitante (2)"]
    opciones_calculo = 3
elif categoria == "Over / Under (Goles/Puntos)":
    labels = ["Over (Más de)", "Under (Menos de)", ""]
    opciones_calculo = 2
elif categoria == "Hándicap Asiático":
    labels = ["Hándicap A", "Hándicap B", ""]
    opciones_calculo = 2
else:
    labels = ["Selección A", "Selección B", ""]
    opciones_calculo = 2

st.subheader(f"📍 Datos de Pinnacle para {categoria}")

# Inputs de cuotas de Pinnacle
col1, col2, col3 = st.columns(3)
with col1:
    p_a = st.number_input(f"Pinnacle: {labels[0]}", min_value=1.01, value=2.10, step=0.01)
with col2:
    if opciones_calculo == 3:
        p_x = st.number_input(f"Pinnacle: {labels[1]}", min_value=1.01, value=3.40, step=0.01)
    else:
        p_x = 0
with col3:
    p_b = st.number_input(f"Pinnacle: {labels[2] if opciones_calculo == 3 else labels[1]}", min_value=1.01, value=1.85, step=0.01)

# --- CÁLCULOS MATEMÁTICOS ---
prob_a = 1 / p_a
prob_b = 1 / p_b
prob_x = 1 / p_x if p_x > 0 else 0
margin = (prob_a + prob_b + prob_x) - 1
total_prob = prob_a + prob_b + prob_x

# Cuotas Justas (Sin margen)
c_justa_a = 1 / (prob_a / total_prob)
c_justa_b = 1 / (prob_b / total_prob)
c_justa_x = 1 / (prob_x / total_prob) if p_x > 0 else 0

st.markdown("---")

# --- COMPARACIÓN CON TU CASA ---
st.subheader("💰 Tu Apuesta")
c_bet1, c_bet2 = st.columns(2)

with c_bet1:
    lista_opciones = [labels[0], labels[1]] if opciones_calculo == 3 else [labels[0], labels[1]]
    if opciones_calculo == 3:
        lista_opciones = [labels[0], "Empate (X)", labels[2]]
        
    seleccion_usuario = st.selectbox("¿A qué vas a apostar?", lista_opciones)
with c_bet2:
    cuota_tuya = st.number_input("Cuota en tu casa (Winamax, YoSports, etc.)", min_value=1.01, value=2.20, step=0.01)

# Asignar cuota justa según selección
if seleccion_usuario == labels[0]:
    justa_final = c_justa_a
elif seleccion_usuario == labels[1] or seleccion_usuario == "Empate (X)":
    justa_final = c_justa_x if opciones_calculo == 3 else c_justa_b
else:
    justa_final = c_justa_b

# Calcular EV (Yield esperado)
ev = (cuota_tuya / justa_final) - 1

# --- RESULTADO VISUAL ---
st.markdown("### 📊 Análisis de Inversión")

if ev > 0:
    st.balloons()
    st.success(f"✅ **¡VALOR DETECTADO!** Yield esperado: **+{ev*100:.2f}%**")
    st.write(f"Estás comprando a **{cuota_tuya:.2f}** algo que tiene un precio real de **{justa_final:.2f}**")
    
    # Consejos de Stake
    if ev > 0.10:
        st.warning("⚠️ **EV muy alto (+10%):** Verifica que no sea un error de la casa o una alineación de última hora.")
else:
    st.error(f"❌ **SIN VALOR.** EV: **{ev*100:.2f}%**")
    st.write(f"La cuota justa es **{justa_final:.2f}**. Tu casa te ofrece una cuota pobre de **{cuota_tuya:.2f}**.")

# Sidebar de Cuotas Justas
st.sidebar.markdown("---")
st.sidebar.subheader("📈 Cuotas Justas")
st.sidebar.write(f"{labels[0]}: **{c_justa_a:.2f}**")
if opciones_calculo == 3:
    st.sidebar.write(f"Empate: **{c_justa_x:.2f}**")
st.sidebar.write(f"{labels[2] if opciones_calculo == 3 else labels[1]}: **{c_justa_b:.2f}**")
st.sidebar.info(f"Margen de Pinnacle: {margin*100:.2f}%")