import streamlit as st
import pandas as pd
import numpy as np
from utils.cache import get_cache_dir, write_json_cache, read_json_cache


st.set_page_config(page_title="Streamlit Desktop Demo")

st.title("Streamlit Desktop Demo")

st.sidebar.header("Controls")
# restore ui state (rows/cols) if available
ui_cached = read_json_cache("ui_state") or {}
default_rows = ui_cached.get("rows", 100)
default_cols = ui_cached.get("cols", 2)

rows = st.sidebar.slider("Rows", min_value=10, max_value=1000, value=int(default_rows))
cols_options = [1, 2, 3, 4]
cols_index = cols_options.index(int(default_cols)) if int(default_cols) in cols_options else 1
cols = st.sidebar.selectbox("Columns", options=cols_options, index=cols_index)

cache_key = f"generated_{rows}x{cols}"

# Cache controls
st.sidebar.markdown("---")
if st.sidebar.button("Clear cache"):
    cache_dir = get_cache_dir()
    removed = []
    failed = []
    try:
        from pathlib import Path
        p = Path(cache_dir)
        if p.exists():
            for f in p.glob("*.json"):
                try:
                    f.unlink()
                    removed.append(str(f))
                except Exception as e:
                    failed.append((str(f), str(e)))
    except Exception as e:
        st.error(f"Could not clear cache: {e}")

    if removed:
        st.success(f"Removed {len(removed)} cache files")
        for r in removed:
            st.write(r)
    if failed:
        st.warning("Some files could not be removed:")
        for f, err in failed:
            st.write(f"{f}: {err}")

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
        # also save UI state (rows/cols)
        try:
            write_json_cache("ui_state", {"rows": rows, "cols": cols})
        except Exception:
            pass
        st.write(f"Cached to: {get_cache_dir()}")
    except Exception as e:
        st.warning(f"Could not write cache: {e}")
else:
    if cached is None:
        st.write("Use the sidebar to generate random data and show a chart.")
