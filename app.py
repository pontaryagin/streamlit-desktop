import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Streamlit Desktop Demo")

st.title("Streamlit Desktop Demo")

st.sidebar.header("Controls")
rows = st.sidebar.slider("Rows", min_value=10, max_value=1000, value=100)
cols = st.sidebar.selectbox("Columns", options=[1, 2, 3, 4], index=1)

if st.sidebar.button("Generate"):
    data = np.random.randn(rows, cols)
    df = pd.DataFrame(data, columns=[f"col_{i+1}" for i in range(cols)])
    st.success(f"Generated {rows}×{cols} random data")
    st.dataframe(df)
    st.line_chart(df)
else:
    st.write("Use the sidebar to generate random data and show a chart.")
