##importando as bibliotecas
import pandas as pd     ##maninulacao de arquivos
import streamlit as st  ##configuracao da pagina

##configurando a pagina
st.set_page_config(
    page_title = 'Aula 01 Streamlit',
    page_icon = ':fire:'
    layout = 'wide'
)

##titulo da pagina
st.title('Esse é um título. É como se fosse a tag H1 em html.')

#cabecalho da pagina
st.header('Esse é um cabeçalho. É como se fosse uma tag H3 em html.')

#sub cabecalho da pagina
st.subheader('Esse é um sub cabe~çalho. É como se fosse a tag H4 em html.')


#Escrita 
st.write('Esse é a escrita normal. Como se fosse o texto de leitura normal em um site.')
st.write(r'\n')     #pular uma linha    


st.markdown('A linguagem de marcacao de Markdown é otima para estilzar textos, criar tabelas, colocar imagens,')

st.markdown('')

