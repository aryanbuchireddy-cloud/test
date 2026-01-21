# app.py
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Simple Streamlit App", page_icon="✅", layout="wide")

st.title("✅ Simple Streamlit App")
st.caption("Upload a CSV → preview → filter → download")

with st.sidebar:
    st.header("Controls")
    uploaded = st.file_uploader("Upload a CSV", type=["csv"])
    max_rows = st.slider("Preview rows", 5, 200, 25)

if not uploaded:
    st.info("Upload a CSV to get started.")
    st.stop()

# Load
df = pd.read_csv(uploaded)

# Preview
st.subheader("Preview")
st.dataframe(df.head(max_rows), use_container_width=True)

# Basic stats
st.subheader("Quick summary")
c1, c2, c3 = st.columns(3)
c1.metric("Rows", f"{len(df):,}")
c2.metric("Columns", f"{df.shape[1]:,}")
c3.metric("Missing cells", f"{int(df.isna().sum().sum()):,}")

# Filter
st.subheader("Filter")
col = st.selectbox("Pick a column to filter", df.columns)
query = st.text_input("Contains (case-insensitive)", "")

filtered = df
if query.strip():
    filtered = df[df[col].astype(str).str.contains(query, case=False, na=False)]

st.write(f"Filtered rows: **{len(filtered):,}**")
st.dataframe(filtered, use_container_width=True)

# Download
st.download_button(
    "⬇️ Download filtered CSV",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="filtered.csv",
    mime="text/csv",
)
