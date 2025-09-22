import streamlit as st
import pandas as pd
import numpy as np
from utils.cache import get_cache_dir, write_json_cache, read_json_cache


st.set_page_config(page_title="Streamlit Desktop Demo")

st.title("Streamlit Desktop Demo")

st.sidebar.header("Controls")
rows = st.sidebar.slider("Rows", min_value=10, max_value=1000, value=100)
cols = st.sidebar.selectbox("Columns", options=[1, 2, 3, 4], index=1)

cache_key = f"generated_{rows}x{cols}"

# Try to load cached data first
cached = read_json_cache(cache_key)
if cached is not None:
    try:
        df = pd.DataFrame(cached)
        st.info(f"Loaded cached {rows}×{cols} data")
        st.dataframe(df)
        st.line_chart(df)
    except Exception:
        # If cache incompatible, remove it and continue
        pass

if st.sidebar.button("Generate"):
    data = np.random.randn(rows, cols)
    df = pd.DataFrame(data, columns=[f"col_{i+1}" for i in range(cols)])
    st.success(f"Generated {rows}×{cols} random data")
    st.dataframe(df)
    st.line_chart(df)

    # write cache (store as records for JSON friendliness)
    try:
        write_json_cache(cache_key, df.to_dict(orient="records"))
        st.write(f"Cached to: {get_cache_dir()}")
    except Exception as e:
        st.warning(f"Could not write cache: {e}")
else:
    if cached is None:
        st.write("Use the sidebar to generate random data and show a chart.")
