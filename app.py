import streamlit as st
import pandas as pd
st.write("Hello World 2")
st.markdown('# Заголовок')
st.markdown('## Заголовок2')
st.markdown("- яблоко")



with st.sidebar: 

    age = st.slider('Возраст', 0, 150, 25)
    st.write("Ваш возраст:", age)

    if st.button('Нажми на эту кнопку'):
        st.write('Вы нажали на кнопку')


    check = st.checkbox("Выбор")
    if check:
        st.write("Это ваш выбор")


data = {"col1": [1,age],
        "col2": [3,4]}
df = pd.DataFrame(data)
st.dataframe(df)

st.write("Ваш возраст:", age)
st.write("Линейний график")
st.line_chart(df)

st.write("Диаграмма с областями")
st.area_chart(df)