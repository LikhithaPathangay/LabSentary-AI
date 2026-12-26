
import streamlit as st
from ai_engine import analyze_equipment
from equipment_data import (
    get_equipment_names,
    get_common_issues
)
from report_generator import generate_report

st.set_page_config(
    page_title="LabSentry AI",
    page_icon="🔬",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #101923;
    color: #edf4f7;
}
h1, h2, h3 {
    color: #78d6ce;
}
.stButton > button {
    background: #168b83;
    color: white;
    border-radius: 9px;
    border: none;
    font-weight: bold;
}
.stButton > button:hover {
    background: #20a69b;
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("🔬 LabSentry AI")
st.subheader("Intelligent Laboratory Equipment Troubleshooting")

st.write(
    "Identify potential equipment problems, "
    "understand possible causes and receive "
    "structured maintenance guidance."
)

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Equipment information")

    equipment = st.selectbox(
        "Select laboratory equipment",
        get_equipment_names()
    )

    issues = get_common_issues(equipment)

    issue = st.selectbox(
        "Select the reported problem",
        issues
    )

with col2:
    st.markdown("### Problem description")

    description = st.text_area(
        "Describe what happened",
        placeholder=(
            "Example: The centrifuge started "
            "vibrating unusually during operation..."
        ),
        height=150
    )

st.markdown("### Equipment image (optional)")

uploaded_image = st.file_uploader(
    "Upload a clear equipment image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_image:
    st.image(
        uploaded_image,
        caption="Uploaded equipment image",
        width=350
    )

st.info(
    "For safety, do not upload images containing "
    "confidential patient information or sensitive "
    "laboratory records."
)

st.divider()

if st.button("🔍 Analyze Equipment", use_container_width=True):

    if not description.strip() and issue == "Other problem":
        st.warning("Please describe the equipment problem.")

    else:
        with st.spinner(
            "LabSentry AI is analyzing the reported problem..."
        ):
            try:
                result = analyze_equipment(
                    equipment=equipment,
                    issue=issue,
                    description=description,
                    image=uploaded_image
                )

                st.session_state["analysis"] = result
                st.session_state["equipment"] = equipment
                st.session_state["issue"] = issue
                st.session_state["description"] = description

            except Exception as error:
                st.error(
                    "Analysis could not be completed. "
                    "Check your API configuration and try again."
                )
                st.exception(error)

if "analysis" in st.session_state:

    st.divider()
    st.markdown("## 🧠 AI Analysis Results")

    st.markdown(st.session_state["analysis"])

    report = generate_report(
        st.session_state["equipment"],
        st.session_state["issue"],
        st.session_state["description"],
        st.session_state["analysis"]
    )

    st.download_button(
        label="📄 Download Maintenance Report",
        data=report,
        file_name="LabSentry_AI_Report.txt",
        mime="text/plain",
        use_container_width=True
    )

st.divider()

st.caption(
    "LabSentry AI | AI-assisted laboratory equipment "
    "troubleshooting | Always follow manufacturer "
    "instructions and qualified technician guidance."
)
