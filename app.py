import streamlit as st
st.title("我的第一格網頁")
st.write("在vsc裡跑起來了")

name=st.text_input("輸入你的名字")
if st.button("打招呼"):
    st.success(f"哈囉{name}，歡迎來到 Streamlit!")
