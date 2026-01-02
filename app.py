import streamlit as st
import time

# Interface Jarvis
st.set_page_config(page_title="J.A.R.V.I.S. PROTOCOL", layout="centered")

def jarvis_falar(texto):
    js = f"<script>var m=new SpeechSynthesisUtterance('{texto}');m.lang='pt-BR';window.speechSynthesis.speak(m);</script>"
    st.components.v1.html(js, height=0)

st.title("🛡️ PROTOCOLO DE PAGAMENTO")

# 1. Câmera para escanear
foto = st.camera_input("J.A.R.V.I.S. AGUARDANDO QR CODE")

if foto:
    # Jarvis fala a frase curta que você pediu
    jarvis_falar("QR code encontrado. Posso pagar, Gabriel?")
    st.success("✅ CÓDIGO IDENTIFICADO")
    
    # 2. Botão que processa e leva ao Mercado Pago
    if st.button("PAGAR"):
        jarvis_falar("Processando. Abrindo Mercado Pago.")
        
        with st.status("CONECTANDO AO BANCO...", expanded=False) as s:
            time.sleep(1.5)
            s.update(label="REDIRECIONANDO...", state="complete")
        
        # Link que tenta abrir o App do Mercado Pago diretamente no celular
        st.markdown(f'''
            <meta http-equiv="refresh" content="0; url=mercadopago://payments/main">
            <a href="mercadopago://payments/main" target="_self">
                <button style="width:100%; height:50px; background-color:#009EE3; color:white; border:none; border-radius:5px; font-weight:bold;">
                    ABRIR MERCADO PAGO MANUALMENTE
                </button>
            </a>
            ''', unsafe_allow_html=True)