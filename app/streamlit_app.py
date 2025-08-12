import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Banking Analytics — Mini App", layout="wide")

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "banking.csv"

st.title("🏦 Banking Analytics — Mini App")

# Data loader with fallback to uploader
def load_data():
    if DATA_PATH.exists():
        return pd.read_csv(DATA_PATH)
    st.info("`data/raw/banking.csv` not found. Upload a CSV to preview.")
    file = st.file_uploader("Upload banking CSV", type=["csv"])
    if file:
        return pd.read_csv(file)
    return None

df = load_data()

if df is not None:
    st.subheader("Data Preview")
    st.dataframe(df.head(50), use_container_width=True)

    # Basic profiling
    with st.expander("Dataset summary", expanded=False):
        st.write("Rows:", len(df))
        st.write("Columns:", len(df.columns))
        st.write(df.dtypes)

    # Select numeric columns for KPIs
    num_cols = df.select_dtypes(include="number").columns.tolist()
    if num_cols:
        st.subheader("Quick KPIs")
        sel = st.multiselect("Pick up to 4 numeric columns", num_cols, default=num_cols[:4])
        k = min(4, len(sel))
        if k:
            cols = st.columns(k)
            for i, c in enumerate(sel[:k]):
                cols[i].metric(label=c, value=f"{df[c].sum():,.2f}")
    else:
        st.warning("No numeric columns detected for KPIs.")

    # Simple charts
    if num_cols:
        st.subheader("Charts")
        x_opt = st.selectbox("X (categorical)", [c for c in df.columns if df[c].dtype == 'object'] + ["(None)"])
        y_opt = st.selectbox("Y (numeric)", num_cols)
        if x_opt != "(None)":
            st.bar_chart(df.groupby(x_opt)[y_opt].sum())
        else:
            st.line_chart(df[y_opt])
else:
    st.stop()

st.caption("Tip: put your CSV at `data/raw/banking.csv` to skip uploading next time.")