import streamlit as st
import numpy as np

st.set_page_config(page_title="Simulador de Riesgo de Cobranza", layout="wide")

st.title("📊 Riesgo de Cobranza")
st.markdown(
    "Esta app estima el **riesgo de incumplimiento** usando reglas "
    "simples basadas en comportamiento de pago y nivel de deuda."
)

st.divider()

# ============================
# INPUTS
# ============================
col1, col2 = st.columns(2)

with col1:
    st.subheader("📅 Comportamiento de pago")
    dias_atraso = st.slider("Días de atraso", 0, 180, 10)
    meses_nor_1m = st.slider("Meses deuda NOR100 (1M)", 0, 12, 1)
    meses_nor_3m = st.slider("Meses deuda NOR100 (3M)", 0, 12, 2)
    cuotas_atraso = st.slider("Cuotas con atraso >15 días (3M)", 0, 24, 0)

with col2:
    st.subheader("💰 Nivel de deuda")
    deuda_nor = st.number_input("Máx. deuda NOR (1M)", min_value=0.0, value=500.0)
    deuda_cpp = st.number_input("Máx. deuda CPP (12M)", min_value=0.0, value=0.0)
    deuda_per = st.number_input("Máx. deuda PER (12M)", min_value=0.0, value=0.0)

st.subheader("📊 Calificaciones")
col3, col4, col5, col6 = st.columns(4)

with col3:
    calif_directo = st.slider("Calif. directa RCC (3M)", 0, 5, 1)
with col4:
    calif_vig_6m = st.slider("Calif. vigente RCC (6M)", 0, 5, 1)
with col5:
    calif_vig_3m = st.slider("Calif. vigente RCC (3M)", 0, 5, 1)
with col6:
    cuotas_cusco = st.slider("Deuda vigente Cusco (12M)", 0, 10000, 0)

# ============================
# FUNCIÓN DE RIESGO (SIMULACIÓN)
# ============================
def calcular_riesgo():
    score = 0

    score += dias_atraso * 0.8
    score += meses_nor_1m * 3
    score += meses_nor_3m * 2
    score += cuotas_atraso * 1.5

    score += deuda_nor * 0.002
    score += deuda_cpp * 0.004
    score += deuda_per * 0.006

    score += calif_directo * 4
    score += calif_vig_6m * 2
    score += calif_vig_3m * 2
    score += cuotas_cusco * 0.001

    return score

# ============================
# BOTÓN
# ============================
if st.button("🔍 Simular riesgo de cobranza", use_container_width=True):

    score = calcular_riesgo()

    st.subheader("📌 Resultado de la simulación")
    st.metric("Score de riesgo", f"{score:.2f}")

    if score < 40:
        st.success("🟢 RIESGO BAJO")
        st.progress(0.25)
        st.markdown("El cliente presenta **buen comportamiento de pago**.")
    elif score < 80:
        st.warning("🟡 RIESGO MEDIO")
        st.progress(0.55)
        st.markdown("El cliente requiere **seguimiento preventivo**.")
    else:
        st.error("🔴 RIESGO ALTO")
        st.progress(0.9)
        st.markdown("El cliente presenta **alto riesgo de incumplimiento**.")

st.caption(
    "⚠️ Este simulador es una aproximación académica. "
    "No reemplaza modelos estadísticos o de machine learning."
)

