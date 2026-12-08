

import os
import sys
import time

import streamlit as st

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from member1_app.pdf_utils import clean_text, read_pdf          # Member 1
from member2_agent.agent import run_agent                        # Member 2
from member3_design.styles import HEADER_HTML, VERDICT_MESSAGES  # Member 3
from member4_data.logger import get_stats, load_log, save_log    # Member 4

SAMPLE_TEXT = """Photosynthesis is the process by which green plants, algae and some bacteria convert light energy into chemical energy. It takes place mainly in the leaves of plants, inside small structures called chloroplasts. Chloroplasts contain a green pigment called chlorophyll, which absorbs sunlight, mostly in the red and blue parts of the spectrum.

The process has two main stages. In the light-dependent reactions, light energy is used to split water molecules into oxygen, protons and electrons. The oxygen is released into the air as a by-product, and the captured energy is stored in the molecules ATP and NADPH. In the second stage, called the Calvin cycle, the plant uses ATP and NADPH to turn carbon dioxide from the air into glucose, a simple sugar.

The overall result of photosynthesis is that carbon dioxide and water are converted into glucose and oxygen. Plants use glucose for growth and as a store of energy, often converting it into starch. Photosynthesis is important for life on Earth because it produces the oxygen that most organisms breathe and forms the base of nearly every food chain."""

st.set_page_config(page_title="Content Transformer", page_icon="🧠")
st.markdown(HEADER_HTML, unsafe_allow_html=True)

kind = st.sidebar.radio("What do you want?", ["Summary", "Quiz", "Report"])
level = st.sidebar.selectbox("Reader level", ["Beginner", "Intermediate", "Advanced"])


def load_sample():
    st.session_state["text"] = SAMPLE_TEXT


tab1, tab2 = st.tabs(["Transform", "Usage log"])

with tab1:
    source = st.radio("Source", ["Paste text", "Upload PDF"], horizontal=True)
    raw = ""
    if source == "Paste text":
        raw = st.text_area("Paste your text here", height=200, key="text")
        st.button("Use sample text", on_click=load_sample)
    else:
        pdf = st.file_uploader("Upload a PDF", type="pdf")
        if pdf:
            try:
                raw = read_pdf(pdf)
                st.caption(f"Read {len(raw)} characters from the PDF")
            except Exception as e:
                st.error(f"Could not read this PDF: {e}")

    if st.button(f"Generate {kind}", type="primary"):
        text, was_cut = clean_text(raw)
        if len(text) < 100:
            st.error("Please give at least 100 characters of text.")
        else:
            if was_cut:
                st.info("Your text was long, so only the first part was used.")
            start = time.time()
            try:
                with st.spinner("Step 1: generating... Step 2: reviewing..."):
                    result = run_agent(text, kind, level)
                st.session_state["result"] = result
                save_log(kind, level, len(text), len(result["final"]), result["verdict"],
                         time.time() - start, True)
            except Exception as e:
                st.error(f"Something went wrong: {e}")
                save_log(kind, level, len(text), 0, "ERROR", time.time() - start, False)
                st.session_state.pop("result", None)

    result = st.session_state.get("result")
    if result:
        st.divider()
        style, message = VERDICT_MESSAGES[result["verdict"]]
        getattr(st, style)(message)
        if result["notes"]:
            st.caption("Reviewer notes: " + result["notes"])
        st.markdown(result["final"])
        st.download_button("⬇️ Download", result["final"], file_name="output.md")
        with st.expander("Copy as plain text"):
            st.code(result["final"], language="markdown")   # has a copy icon in the corner

with tab2:
    log = load_log()
    if log.empty:
        st.info("No runs yet.")
    else:
        stats = get_stats(log)
        c1, c2, c3 = st.columns(3)
        c1.metric("Total runs", stats["runs"])
        c2.metric("Avg time (s)", stats["avg_seconds"])
        c3.metric("Review pass rate", f"{stats['pass_rate']}%")
        st.bar_chart(log["output_type"].value_counts())
        st.dataframe(log.tail(20))
