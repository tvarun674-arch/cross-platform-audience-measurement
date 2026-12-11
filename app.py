import streamlit as st
from model import run
st.set_page_config(page_title="cross-platform-audience-measurement",layout="wide")
st.title("cross platform audience measurement")
st.caption("Reproducible synthetic data research prototype")
if st.button("Run analysis"):
    metrics,table=run()
    st.json(metrics)
    st.dataframe(table)
    st.download_button("Download CSV",table.to_csv(index=False),"results.csv")
    st.line_chart(table.select_dtypes("number").head(200))
