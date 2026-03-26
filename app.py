import streamlit as st

st.title('My Streamlit Toolkit App')
st.sidebar.header('Navigation')
st.sidebar.write('Use this app to explore Streamlit!')

st.header('What is Streamlit?')
st.write('Streamlit is a Python library that lets you build web apps easily.')

st.header('Features')
col1, col2 = st.columns(2)
col1.success('Easy to use')
col2.success('Fast to build')

name = st.text_input('Enter your name')
if name:
    st.write(f'Hello {name}, welcome to Streamlit!')
