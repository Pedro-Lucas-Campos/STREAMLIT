import streamlit as st

st.set_page_config(layout='wide',initial_sidebar_state='collapsed',page_title='VAMOS JOGAR VAVA BEQUINHA')

st.title("BEQUINHA ACEITAS JOGAR VAVA COMIGO????",text_alignment='center')
st.header('',divider='violet')
col1,col2 = st.columns(2)
with col1:
    sim = st.button('SIM',use_container_width=True)
    if sim:
        st.switch_page(r'pages/yes.py')
with col2:
    nao = st.button('NÃO',use_container_width=True)
    if nao:
        st.switch_page(r'pages/no.py')
col4,col3 = st.columns(2)
with col4:
    st.image(r"WhatsApp Image 2026-03-09 at 12.21.56 (1).jpeg",output_format='JPEG')
    
with col3:
    st.image(r"image.png")