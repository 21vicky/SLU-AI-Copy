import streamlit as st
import pandas as pd
import plotly.express as px

from predict import predict_intent


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="SLU-AI | Command Intelligence",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

.stApp {
    background: #0b1120;
    color: #e2e8f0;
}

[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #263449;
}

.hero {
    padding: 35px 25px;
    border-radius: 20px;
    background: linear-gradient(
        120deg, #172554, #312e81, #4338ca
    );
    text-align: center;
    border: 1px solid #4f46e5;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 5px;
}

.hero h3 {
    color: #c7d2fe;
    font-weight: 500;
}

.hero p {
    color: #dbeafe;
    font-size: 15px;
}

.section-title {
    font-size: 22px;
    font-weight: 700;
    color: #e2e8f0;
    margin-top: 15px;
    margin-bottom: 12px;
}

.info-card {
    background: #151f32;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #293850;
    margin-bottom: 15px;
    transition: 0.2s ease;
}

.info-card:hover {
    border-color: #6366f1;
}

.info-label {
    color: #94a3b8;
    font-size: 12px;
    margin-bottom: 7px;
}

.info-value {
    color: #f8fafc;
    font-size: 22px;
    font-weight: 700;
}

.small-note {
    color: #94a3b8;
    font-size: 12px;
}

div.stButton > button {
    background: linear-gradient(90deg, #4f46e5, #6366f1);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
    font-weight: 600;
    transition: 0.2s;
}

div.stButton > button:hover {
    background: linear-gradient(90deg, #4338ca, #4f46e5);
    color: white;
    border: none;
}

.stTextInput input {
    background: #151f32;
    color: white;
    border: 1px solid #334155;
    border-radius: 10px;
}

div[data-testid="stMetric"] {
    background: #151f32;
    border: 1px solid #293850;
    padding: 18px;
    border-radius: 14px;
}

hr {
    border-color: #293850;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "result" not in st.session_state:
    st.session_state.result = None

if "command_history" not in st.session_state:
    st.session_state.command_history = []

if "command_input" not in st.session_state:
    st.session_state.command_input = ""

if "example_choice" not in st.session_state:
    st.session_state.example_choice = "Choose an example"


# --------------------------------------------------
# EXAMPLE COMMANDS
# --------------------------------------------------

example_commands = [
    "Choose an example",
    "Wake me up at 6 AM tomorrow",
    "Remind me to call my friend tomorrow",
    "What's the weather in Chennai?",
    "Play some Tamil songs",
    "Open Chrome",
    "Search for Python tutorials",
    "What time is it?",
    "Good morning"
]


def load_example():
    selected = st.session_state.example_choice

    if selected == "Choose an example":
        st.session_state.command_input = ""
    else:
        st.session_state.command_input = selected


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>🧠 SLU-AI</h1>
    <h3>Spoken Language Understanding</h3>
    <p>
        Intelligent Command Analysis |
        Intent Classification |
        Entity Extraction
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("🧠 SLU-AI")
    st.caption("COMMAND INTELLIGENCE SYSTEM")

    st.divider()

    st.markdown("### 📌 Project Overview")

    st.write("**Challenge:** Day 22 / 30")
    st.write("**Model:** TF-IDF + Logistic Regression")
    st.write("**Entity Extraction:** Regex-based")
    st.write("**Intent Classes:** 8")

    st.divider()

    st.markdown("### 🎯 Supported Intents")

    intents = [
        ("⏰", "Set Alarm"),
        ("🔔", "Create Reminder"),
        ("🌦️", "Get Weather"),
        ("🎵", "Play Music"),
        ("💻", "Open Application"),
        ("🔎", "Search Web"),
        ("🕒", "Get Time"),
        ("👋", "Greeting")
    ]

    for emoji, intent in intents:
        st.write(f"{emoji}  {intent}")

    st.divider()

    st.markdown("### 📊 Session Statistics")

    st.metric(
        "Commands Analysed",
        len(st.session_state.command_history)
    )

    st.metric(
        "Unique Commands",
        len(set(st.session_state.command_history))
    )

    st.caption(
        "SLU-AI analyses commands and extracts information. "
        "It does not currently execute alarms, reminders "
        "or applications."
    )


# --------------------------------------------------
# COMMAND INPUT
# --------------------------------------------------

st.markdown(
    '<div class="section-title">🎤 Command Understanding</div>',
    unsafe_allow_html=True
)

st.write(
    "Enter a natural-language command. "
    "SLU-AI will identify the intent and extract relevant information."
)

st.selectbox(
    "💡 Try an example command",
    example_commands,
    key="example_choice",
    on_change=load_example
)

command = st.text_input(
    "Your command",
    key="command_input",
    placeholder="Example: Remind me to call my friend tomorrow"
)

col_analyze, col_clear = st.columns([3, 1])

with col_analyze:
    analyze = st.button(
        "🚀 Analyse Command",
        use_container_width=True
    )

with col_clear:
    clear = st.button(
        "🗑️ Clear Results",
        use_container_width=True
    )


# --------------------------------------------------
# BUTTON ACTIONS
# --------------------------------------------------

if clear:
    st.session_state.result = None
    st.rerun()


if analyze:

    if not command.strip():

        st.warning("Please enter a command before analysing.")

    else:

        with st.spinner("🧠 Understanding your command..."):

            try:
                result = predict_intent(command.strip())

                if not isinstance(result, dict):
                    raise ValueError("Unexpected prediction output.")

                if not all(
                    key in result
                    for key in ["intent", "confidence", "entities",
                                "top_predictions"]
                ):
                    raise ValueError("Prediction output is missing required fields.")

                st.session_state.result = result

                st.session_state.command_history.append(
                    command.strip()
                )

                st.session_state.command_history = (
                    st.session_state.command_history[-20:]
                )

            except Exception as error:
                st.error(f"Analysis failed: {error}")


# --------------------------------------------------
# RESULTS DASHBOARD
# --------------------------------------------------

result = st.session_state.result

if result:

    st.divider()

    st.markdown(
        '<div class="section-title">📊 Analysis Dashboard</div>',
        unsafe_allow_html=True
    )

    # Main metrics

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "🎯 Detected Intent",
            result["intent"].replace("_", " ").title()
        )

    with col2:
        confidence = float(result["confidence"])

        st.metric(
            "📈 Model Confidence",
            f"{confidence:.2f}%"
        )

    with col3:
        entities = result["entities"] or {}

        st.metric(
            "🏷️ Entities Found",
            len(entities)
        )

    # Confidence indicator

    st.markdown("#### Confidence Indicator")

    st.progress(
        min(max(confidence / 100, 0.0), 1.0)
    )

    if confidence < 60:

        st.warning(
            "Low confidence: review the predicted intent. "
            "More varied training examples may improve performance."
        )

    else:

        st.success(
            "The model has a stronger prediction for this command."
        )

    st.caption(
        "Confidence is the model's estimated class probability, "
        "not a guarantee that the prediction is correct."
    )

    # Entity extraction

    st.divider()

    st.markdown(
        '<div class="section-title">🏷️ Extracted Entities</div>',
        unsafe_allow_html=True
    )

    if entities:

        entity_df = pd.DataFrame([
            {
                "Entity Type": key.replace("_", " ").title(),
                "Extracted Value": value
            }
            for key, value in entities.items()
        ])

        st.dataframe(
            entity_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No entities were detected for this command.")

    # Top predictions chart

    st.divider()

    st.markdown(
        '<div class="section-title">📈 Top 3 Intent Predictions</div>',
        unsafe_allow_html=True
    )

    prediction_df = pd.DataFrame(
        result["top_predictions"]
    )

    if (
        not prediction_df.empty
        and {"intent", "confidence"}.issubset(prediction_df.columns)
    ):

        prediction_df["intent"] = (
            prediction_df["intent"]
            .astype(str)
            .str.replace("_", " ", regex=False)
            .str.title()
        )

        prediction_df["confidence"] = pd.to_numeric(
            prediction_df["confidence"],
            errors="coerce"
        )

        prediction_df = prediction_df.dropna(
            subset=["confidence"]
        )

        prediction_df = prediction_df.sort_values(
            "confidence",
            ascending=True
        )

        if not prediction_df.empty:

            fig = px.bar(
                prediction_df,
                x="confidence",
                y="intent",
                orientation="h",
                text="confidence",
                labels={
                    "confidence": "Confidence (%)",
                    "intent": "Predicted Intent"
                },
                title="Model Prediction Comparison"
            )

            fig.update_traces(
                texttemplate="%{text:.2f}%",
                textposition="outside",
                marker_color="#6366f1",
                cliponaxis=False
            )

            max_confidence = prediction_df["confidence"].max()

            fig.update_layout(
                template="plotly_dark",
                height=350,
                xaxis=dict(
                    range=[
                        0,
                        min(100, max(60, max_confidence + 15))
                    ],
                    title="Confidence (%)"
                ),
                yaxis_title="",
                showlegend=False,
                margin=dict(
                    l=20,
                    r=50,
                    t=60,
                    b=30
                )
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:
            st.info("No valid prediction scores are available.")

    else:
        st.info("Top prediction data is unavailable.")

    # Raw output

    with st.expander("🔎 View Raw SLU Output"):

        st.json(result)

    # Command history

    with st.expander("🕘 Recent Command History"):

        if st.session_state.command_history:

            for index, history_item in enumerate(
                reversed(st.session_state.command_history[-10:]),
                start=1
            ):

                st.write(f"**{index}.** {history_item}")

        else:

            st.caption("No commands analysed yet.")


# --------------------------------------------------
# EMPTY STATE
# --------------------------------------------------

else:

    st.info(
        "👋 Welcome! Enter a command above and click "
        "**Analyse Command** to see the results."
    )

    st.markdown("### ✨ What SLU-AI can understand")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown("""
        <div class="info-card">
            <div class="info-label">INTENT CLASSIFICATION</div>
            <div class="info-value">🎯 8 Intents</div>
            <p class="small-note">
                Identify what the user wants to do.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="info-card">
            <div class="info-label">ENTITY EXTRACTION</div>
            <div class="info-value">🏷️ Key Details</div>
            <p class="small-note">
                Extract time, date, location and more.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col3:

        st.markdown("""
        <div class="info-card">
            <div class="info-label">PREDICTION ANALYSIS</div>
            <div class="info-value">📊 Top 3</div>
            <p class="small-note">
                Compare the model's top predictions.
            </p>
        </div>
        """, unsafe_allow_html=True)


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.markdown("""
<div style="text-align:center; padding:15px;">
    <p style="color:#818cf8; font-weight:700;">
        🧠 SLU-AI | Day 22 — 30 Days AI Challenge
    </p>
    <p style="color:#94a3b8; font-size:13px;">
        Built with Python • Scikit-learn • Streamlit • Plotly
    </p>
    <p style="color:#64748b; font-size:11px;">
        Intent Classification + Entity Extraction
    </p>
</div>
""", unsafe_allow_html=True)
