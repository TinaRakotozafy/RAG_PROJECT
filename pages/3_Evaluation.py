import streamlit as st
import plotly.express as px

from src.dashboard.metrics import MonitoringMetrics

metrics = MonitoringMetrics()

st.header("🎯 RAG Evaluation")

rag = metrics.rag_summary()
col1,col2,col3 = st.columns(3)

with col1:

    st.metric(
        "Average Score",
        f"{rag.score.mean():.2f}"
    )

with col2:

    st.metric(
        "Best Score",
        f"{rag.score.max():.2f}"
    )

with col3:

    st.metric(
        "Lowest Score",
        f"{rag.score.min():.2f}"
    )

fig = px.histogram(
    rag,
    x="score",
    nbins=10,
    title="RAG Score Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)
st.subheader("Evaluation Results")

st.dataframe(
    rag,
    use_container_width=True
)