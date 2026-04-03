import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="Personal Performance Diagnostic",
    page_icon="🌡️",
    layout="centered",
    initial_sidebar_state="expanded"
)

st.title("🌡️ Personal Performance Diagnostic")
st.markdown("**For Insurance & Reinsurance Professionals** — A mirror that talks back.")

# Initialize session state
if "step" not in st.session_state:
    st.session_state.step = 1
if "responses" not in st.session_state:
    st.session_state.responses = {}

# Navigation
def next_step():
    st.session_state.step += 1

def prev_step():
    st.session_state.step -= 1

# Sidebar progress
steps = ["How Your Day Feels", "Who You Are at Work", "Where It Hurts", "What You’re Reaching For", "Your Relationship With Technology"]
progress = (st.session_state.step - 1) / len(steps)
st.sidebar.progress(progress)
st.sidebar.markdown(f"**Step {st.session_state.step} of 5** — {steps[st.session_state.step-1]}")

# Step 1: Section A — How Your Day Actually Feels
if st.session_state.step == 1:
    st.header("Section A — How Your Day Actually Feels")
    st.markdown("Answer with how it *feels*, not just the numbers.")

    col1, col2 = st.columns(2)
    with col1:
        meetings = st.slider("Time spent in meetings", 0, 100, 50, help="Barely any → It’s my whole day")
        switching = st.slider("Context switching between apps/tasks", 0, 100, 60)
        prep = st.slider("Preparing for conversations vs having them", 0, 100, 55)
    with col2:
        search_info = st.slider("Searching for information you should already have", 0, 100, 45)
        reactive = st.slider("Day feels reactive vs intentional", 0, 100, 65)

    if st.button("Continue →", type="primary"):
        st.session_state.responses.update({
            "meetings": meetings, "switching": switching, "prep": prep,
            "search_info": search_info, "reactive": reactive
        })
        next_step()
        st.rerun()

# Step 2: Section B — Who You Are at Work
elif st.session_state.step == 2:
    st.header("Section B — Who You Are at Work")
    job_title = st.text_input("Job title", placeholder="e.g. Senior Underwriter, Head of Reinsurance Pricing")
    responsibilities = st.text_area("What you’re responsible for", height=100)
    rely_on = st.text_area("What people rely on you for", height=100)
    decisions = st.text_area("What decisions you make", height=100)
    success = st.text_area("What success looks like", height=100)
    failure = st.text_area("What failure looks like", height=100)
    wish_time = st.text_area("What you wish you had more time for", height=80)

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("← Back"):
            prev_step()
            st.rerun()
    with col2:
        if st.button("Continue →", type="primary"):
            st.session_state.responses.update({
                "job_title": job_title, "responsibilities": responsibilities, "rely_on": rely_on,
                "decisions": decisions, "success": success, "failure": failure, "wish_time": wish_time
            })
            next_step()
            st.rerun()

# Step 3: Section C — Where It Hurts
elif st.session_state.step == 3:
    st.header("Section C — Where It Hurts")
    st.markdown("Which of these feels heavy for you right now? (select all that apply)")

    pain_options = [
        "Preparing for meetings", "Staying on top of email", "Finding information",
        "Understanding data", "Writing documents", "Creating decks", "Managing people",
        "Keeping up with market trends", "Switching between systems", "Staying strategic",
        "Feeling in control of your day"
    ]
    selected_pains = st.multiselect("Select the ones that resonate", pain_options)

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("← Back"):
            prev_step()
            st.rerun()
    with col2:
        if st.button("Continue →", type="primary"):
            st.session_state.responses["pains"] = selected_pains
            next_step()
            st.rerun()

# Step 4: Section D — What You’re Reaching For
elif st.session_state.step == 4:
    st.header("Section D — What You’re Reaching For")
    ambition_options = [
        "I want to be better informed", "I want to be better prepared", "I want to be more strategic",
        "I want to be more efficient", "I want to be more impactful as a leader",
        "I want to be more confident in data", "I want to be more in control of my time",
        "I want to be less overwhelmed", "I want to be more proactive", "I want to be more creative"
    ]
    selected_ambitions = st.multiselect("Which ambitions feel most like you?", ambition_options)
    best_self = st.text_area("When you imagine your best self at work, what does that look like?", height=120)

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("← Back"):
            prev_step()
            st.rerun()
    with col2:
        if st.button("Continue →", type="primary"):
            st.session_state.responses.update({
                "ambitions": selected_ambitions,
                "best_self": best_self
            })
            next_step()
            st.rerun()

# Step 5: Section E — Your Relationship With Technology
elif st.session_state.step == 5:
    st.header("Section E — Your Relationship With Technology")
    ai_comfort = st.slider("How comfortable do you feel with AI tools?", 1, 5, 3)
    data_trust = st.slider("How much do you trust your data?", 1, 5, 3)
    auto_ready = st.slider("How ready are you for automation?", 1, 5, 3)
    tools_enjoy = st.slider("How much do you enjoy experimenting with new tools?", 1, 5, 3)

    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("← Back"):
            prev_step()
            st.rerun()
    with col2:
        if st.button("Generate My Personal Performance Portrait", type="primary"):
            st.session_state.responses.update({
                "ai_comfort": ai_comfort, "data_trust": data_trust,
                "auto_ready": auto_ready, "tools_enjoy": tools_enjoy
            })
            st.session_state.step = 6  # Results
            st.rerun()

# Results Page
elif st.session_state.step == 6:
    responses = st.session_state.responses
    st.success("Your mirror just spoke.")

    st.header("Your Personal Performance Portrait")

    # Narrative Snapshot
    st.subheader("How You Work Today")
    snapshot = f"""
You operate as a **{responses.get('job_title', 'dedicated insurance/reinsurance professional')}** in a high-stakes environment. 
People rely on you for **{responses.get('rely_on', 'critical deliverables')}**. 
Your days blend thoughtful preparation with delivery, yet much of your time feels **{responses.get('reactive', 65)}% reactive**, 
with frequent context switching (**{responses.get('switching', 60)}%**) and searching for information.
    """
    st.markdown(snapshot)

    # Strengths
    st.subheader("Your Strengths")
    strengths = [
        "You absorb complexity quickly and turn it into clear action.",
        "You prepare deeply because excellence matters.",
        "You communicate with clarity and care.",
        "You think strategically even under pressure."
    ]
    for s in strengths:
        st.markdown(f"• {s}")

    # Friction Points
    st.subheader("Your Friction Points")
    for pain in responses.get("pains", []):
        st.markdown(f"• **{pain}** feels heavy right now — and that’s pulling energy from the work that energizes you.")

    # Ambition Profile
    st.subheader("Your Ambition Profile")
    ambitions_text = ", ".join([a.replace("I want to be ", "") for a in responses.get("ambitions", [])])
    st.markdown(f"You’re reaching to be **{ambitions_text}**. When you picture your best self: *“{responses.get('best_self', '')}”*")

    # Expanded Copilot Prescription with Before → After
    st.subheader("Your Copilot Prescription — Real Before → After")
    st.caption("Powered by latest Microsoft 365 Copilot (April 2026): Agent mode, Researcher, Work IQ, Meeting Prep, etc.")

    detailed_map = {
        "Preparing for meetings": {
            "before": "60–90 minutes manually reviewing submissions, emails, and notes.",
            "after": "Copilot in Outlook/Teams summarizes context, extracts risks/sentiment (Meeting Prep + Attachment Summarization), and drafts talking points. Agent mode refines them iteratively.",
            "time": "Saves ~75 minutes per meeting",
            "feature": "Outlook Meeting Prep + Agent mode"
        },
        "Staying on top of email": {
            "before": "30–60 minutes reading long threads.",
            "after": "Copilot summarizes threads and drafts replies in your voice.",
            "time": "Saves ~40 minutes daily",
            "feature": "Outlook Summary + Draft with Copilot"
        },
        "Finding information": {
            "before": "20–40 minutes searching across files and systems.",
            "after": "Copilot Researcher surfaces insights from your documents + market data.",
            "time": "Saves ~25 minutes per search",
            "feature": "Researcher with multi-model intelligence"
        },
        "Understanding data": {
            "before": "45+ minutes manually analyzing spreadsheets.",
            "after": "In Excel, Copilot with Work IQ analyzes data, creates formulas/charts, even on local workbooks.",
            "time": "Saves 35–50 minutes per analysis",
            "feature": "Excel Copilot + Work IQ"
        },
        "Creating decks": {
            "before": "2+ hours building presentations.",
            "after": "PowerPoint Agent mode builds full branded decks from notes/data in one prompt.",
            "time": "Saves 90+ minutes per deck",
            "feature": "PowerPoint Create with Copilot + Agent mode"
        },
        "Keeping up with market trends": {
            "before": "Hours scanning reports and news.",
            "after": "Researcher generates structured market views, exportable directly to PowerPoint/PDF.",
            "time": "Saves 60–90 minutes weekly",
            "feature": "Researcher new output formats"
        }
    }

    for pain in responses.get("pains", []):
        if pain in detailed_map:
            info = detailed_map[pain]
            with st.expander(f"**{pain}** — {info['time']}", expanded=True):
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("**Before Copilot**")
                    st.info(info["before"])
                with col2:
                    st.markdown("**After Copilot**")
                    st.success(info["after"])
                    st.caption(f"Feature: {info['feature']}")

    # Overall benefit
    st.markdown("---")
    st.markdown("### The Transformation")
    st.markdown("With these capabilities, professionals like you typically reclaim **4–9 hours per week** — time you can reinvest in strategic leadership, deeper client relationships, and the work that truly energizes you.")

    # Restart / Download
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Start Over"):
            for key in st.session_state.keys():
                del st.session_state[key]
            st.rerun()
    with col2:
        if st.button("Download Portrait (PDF coming soon)"):
            st.info("In a full deployment this would generate a polished PDF. For now, screenshot or copy the results above.")

    st.caption("Built with empathy and the latest Microsoft Copilot capabilities — April 2026")

# Footer
st.markdown("---")
st.caption("This diagnostic is designed to feel like a coach, not a survey. The output is personalized and grounded in real Microsoft 365 Copilot features.")
