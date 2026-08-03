import streamlit as st
import plotly.express as px
from src.dashboard.metrics import MonitoringMetrics


st.set_page_config(
    page_title="PaymentOps AI Monitoring",
    layout="wide"
)


metrics = MonitoringMetrics()


st.title("💳 PaymentOps AI")

st.caption(
    "Enterprise RAG Assistant for Digital Payments"
)


# ==========================
# KPI Cards
# ==========================

total_traces = metrics.total_traces()

latency = metrics.latency_metrics()

answer = metrics.average_answer_length()


col1, col2, col3, col4 = st.columns(4)


with col1:
    st.metric(
        "Total Requests",
        total_traces
    )


with col2:
    st.metric(
        "Average Latency",
        f"{latency['avg_latency'][0]:.2f}s"
    )


with col3:
    st.metric(
        "Average Answer Length",
        f"{answer['avg_answer'][0]:.0f}"
    )

with col4:

    st.metric(
        "Estimated Cost",
        f"${metrics.total_cost():.4f}"
    )

st.divider()

st.subheader("📈 Requests over time")

requests = metrics.requests_over_time()

fig = px.line(
    requests,
    x="time",
    y="requests",
    markers=True,
    title="Requests over time"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


st.divider()

st.subheader("⏱️ Latency over time")

latency = metrics.latency_over_time()

fig = px.line(
    latency,
    x="time",
    y="latency_seconds",
    markers=True,
    title="Latency over time"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

st.divider()

st.subheader("🔤 Token consumption")

tokens = metrics.token_over_time()

tokens_long = tokens.melt(
    id_vars=["time"],
    value_vars=[
        "input_tokens",
        "output_tokens"
    ],
    var_name="type",
    value_name="tokens"
)

fig = px.line(
    tokens_long,
    x="time",
    y="tokens",
    color="type",
    markers=True,
    title="Token consumption"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# ==========================
# Questions
# ==========================

st.divider()

st.subheader("❓ User Questions")


questions = metrics.top_questions()


st.dataframe(
    questions,
    use_container_width=True
)


# ==========================
# Documents
# ==========================

st.divider()

st.subheader("📚 Retrieved Documents")


documents = metrics.top_documents()


st.dataframe(
    documents,
    use_container_width=True
)


# ==========================
# Model
# ==========================

st.divider()

st.subheader("🤖 Model Usage")


models = metrics.models_used()


st.dataframe(
    models,
    use_container_width=True
)