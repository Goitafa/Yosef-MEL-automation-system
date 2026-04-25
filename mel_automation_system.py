"""
Multi-Framework MEL Automation System
Supports: DAC, USAID, EU, UN
Focus: Monitoring & Assessment (Mid/Final) of LogFrame Indicators

Developed by: Yosef Kinfe
Email: Woyosef@yahoo.com
Version: 1.0
Deployment: Streamlit Cloud (Demo Mode)
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime
import io
import os

# -------------------------------
# DEMO MODE CONFIGURATION
# -------------------------------

# Check if running on Streamlit Cloud and show demo warning
if "STREAMLIT_SHARING" in os.environ or "STREAMLIT_CLOUD" in os.environ or "REPLIT_DEPLOYMENT" in os.environ:
    st.warning("🔐 DEMO MODE - No real data stored. Contact Yosef Kinfe (Woyosef@yahoo.com) for enterprise deployment.")
    
    # Optional password protection for demo (uncomment if desired)
    # password = st.sidebar.text_input("Demo Access Password:", type="password")
    # if password != "MEL2026":
    #     st.sidebar.warning("Please enter the demo password. Contact Yosef at Woyosef@yahoo.com")
    #     st.stop()

# -------------------------------
# PAGE CONFIGURATION WITH DEVELOPER CREDIT
# -------------------------------

st.set_page_config(
    page_title="MEL Automation System - Yosef Kinfe",
    page_icon="📊",
    layout="wide"
)

# -------------------------------
# 1. FRAMEWORK CONFIGURATIONS
# -------------------------------

FRAMEWORKS = {
    "DAC": {
        "criteria": ["Relevance", "Effectiveness", "Efficiency", "Impact", "Sustainability"],
        "weights": [0.25, 0.20, 0.20, 0.20, 0.15],
        "scoring": "1-5 scale (1=Very Poor, 5=Excellent)"
    },
    "USAID": {
        "criteria": ["Relevance", "Effectiveness", "Efficiency", "Sustainability", "Cross-cutting (Gender, Youth)"],
        "weights": [0.25, 0.25, 0.20, 0.15, 0.15],
        "scoring": "1-5 scale"
    },
    "EU": {
        "criteria": ["Relevance", "Coherence", "Effectiveness", "Efficiency", "Impact", "Sustainability"],
        "weights": [0.20, 0.10, 0.20, 0.15, 0.20, 0.15],
        "scoring": "1-6 scale"
    },
    "UN": {
        "criteria": ["Relevance", "Effectiveness", "Efficiency", "Impact", "Sustainability", "Human Rights & Gender Equality"],
        "weights": [0.20, 0.20, 0.15, 0.15, 0.15, 0.15],
        "scoring": "1-5 scale"
    }
}

# -------------------------------
# 2. LOGICAL FRAMEWORK TEMPLATE
# -------------------------------

def get_default_logframe():
    return pd.DataFrame({
        "Level": ["Goal", "Outcome", "Output", "Output", "Activity"],
        "Indicator Name": [
            "Reduced poverty by 20%",
            "# of households with improved income",
            "# of farmers trained",
            "% adoption of new techniques",
            "# of training sessions conducted"
        ],
        "Baseline": [40, 120, 0, 0, 0],
        "Target Mid": [35, 150, 500, 30, 15],
        "Target Final": [20, 200, 1000, 70, 30],
        "Actual Mid": [None, None, None, None, None],
        "Actual Final": [None, None, None, None, None],
        "Unit": ["%", "HH", "farmers", "%", "sessions"],
        "Data Source": ["Survey", "HH survey", "Training records", "Field obs", "Admin data"]
    })

# -------------------------------
# 3. ASSESSMENT ENGINE
# -------------------------------

def traffic_light(actual, target):
    """Returns Red/Amber/Green based on % achievement"""
    if actual is None or target is None or target == 0:
        return "⚪ Not assessed"
    ratio = actual / target
    if ratio >= 0.95:
        return "🟢 Green (On track/Achieved)"
    elif ratio >= 0.70:
        return "🟡 Amber (Partial progress)"
    else:
        return "🔴 Red (Off track)"

def calculate_performance(df, stage="Mid"):
    col_actual = f"Actual_{stage}"
    col_target = f"Target_{stage}"
    df["Achievement_%"] = np.where(
        (df[col_actual].notna()) & (df[col_target] != 0),
        (df[col_actual] / df[col_target]) * 100,
        None
    )
    df["Status"] = df.apply(
        lambda row: traffic_light(row[col_actual] if pd.notna(row[col_actual]) else None,
                                 row[col_target] if pd.notna(row[col_target]) else None),
        axis=1
    )
    return df

def framework_assessment(df_actuals, framework_name, stage):
    """Apply DAC/USAID/EU/UN criteria scoring based on actuals"""
    framework = FRAMEWORKS[framework_name]
    criteria = framework["criteria"]
    weights = framework["weights"]
    
    # Simulate scoring based on average indicator achievement
    avg_achievement = df_actuals["Achievement_%"].mean() if not df_actuals["Achievement_%"].isna().all() else 50
    # Convert to 1-5 scale (or 1-6 for EU)
    max_score = 6 if framework_name == "EU" else 5
    base_score = min(max_score, max(1, (avg_achievement / 100) * max_score))
    
    scores = {}
    for crit in criteria:
        scores[crit] = round(base_score + np.random.uniform(-0.5, 0.5), 1)
        scores[crit] = max(1, min(max_score, scores[crit]))
    
    weighted_score = sum(scores[crit] * weights[i] for i, crit in enumerate(criteria))
    overall = weighted_score / sum(weights) * (20 if max_score==5 else 16.67)
    
    return {
        "framework": framework_name,
        "stage": stage,
        "criteria_scores": scores,
        "total_score_100": round(overall, 1),
        "rating": "Excellent" if overall >= 85 else "Good" if overall >= 70 else "Needs Improvement" if overall >= 50 else "Unsatisfactory"
    }

# -------------------------------
# 4. STREAMLIT UI
# -------------------------------

# Main Title with Developer Credit
st.title("📊 Multi-Framework MEL Automation System")
st.caption("DAC | USAID | EU | UN | LogFrame-based Monitoring & Assessment")

# Sidebar: Project & Framework
with st.sidebar:
    st.header("⚙️ Configuration")
    project_name = st.text_input("Project / Program Name", "Rural Development Project")
    assessment_stage = st.selectbox("Assessment Stage", ["Mid-term", "Final"])
    selected_framework = st.selectbox("MEL Framework", list(FRAMEWORKS.keys()))
    st.info(f"Scoring: {FRAMEWORKS[selected_framework]['scoring']}")
    st.markdown("---")
    uploaded_file = st.file_uploader("Upload LogFrame (Excel)", type=["xlsx"])
    
    if st.button("🚀 Run Automated Assessment", type="primary"):
        st.session_state["run_assessment"] = True
    
    # Developer Credit in Sidebar
    st.markdown("---")
    st.markdown("""
    ### 👨‍💻 Developer
    **Yosef Kinfe**  
    📧 Woyosef@yahoo.com
    
    *MEL Automation System v1.0*
    """)

# Main area: LogFrame editor
col1, col2 = st.columns([1.5, 1])

with col1:
    st.subheader("📋 Logical Framework with Indicators")
    
    if uploaded_file:
        df_logframe = pd.read_excel(uploaded_file, engine="openpyxl")
    else:
        df_logframe = get_default_logframe()
    
    # Editable table for actuals
    stage_col = "Actual_Mid" if assessment_stage == "Mid-term" else "Actual_Final"
    target_col = "Target_Mid" if assessment_stage == "Mid-term" else "Target_Final"
    
    st.write(f"**{assessment_stage} Assessment** — Enter actual values below:")
    edited_df = st.data_editor(
        df_logframe,
        column_config={
            stage_col: st.column_config.NumberColumn("Actual Value", min_value=0, step=1),
            target_col: st.column_config.NumberColumn("Target", disabled=True),
            "Baseline": st.column_config.NumberColumn("Baseline", disabled=True),
        },
        hide_index=True,
        width='stretch'
    )
    
    # Save to session
    st.session_state["logframe"] = edited_df

with col2:
    st.subheader("📈 Performance Dashboard")
    
    if "run_assessment" in st.session_state and st.session_state["run_assessment"]:
        df_processed = calculate_performance(edited_df.copy(), stage=assessment_stage.replace("-term", ""))
        
        st.metric("Average Achievement", 
                  f"{df_processed['Achievement_%'].mean():.1f}%" if not df_processed['Achievement_%'].isna().all() else "N/A")
        
        # Traffic light summary
        status_counts = df_processed["Status"].value_counts()
        st.write("**Status Summary**")
        for status, count in status_counts.items():
            st.write(f"{status}: {count}")
        
        # Framework-specific assessment
        assessment = framework_assessment(df_processed, selected_framework, assessment_stage)
        st.markdown("---")
        st.subheader(f"📌 {selected_framework} Criteria Assessment")
        st.metric("Overall Score (0-100)", f"{assessment['total_score_100']} / 100")
        st.write(f"**Rating:** {assessment['rating']}")
        
        with st.expander("View criteria scores"):
            for crit, score in assessment["criteria_scores"].items():
                st.write(f"{crit}: {score} / {6 if selected_framework=='EU' else 5}")
        
        # Detailed indicators table
        st.subheader("📊 Indicator-level Performance")
        st.dataframe(df_processed[["Indicator Name", "Level", target_col, stage_col, "Achievement_%", "Status"]],
                     width='stretch')
        
        # Export report with metadata
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine="openpyxl") as writer:
            df_processed.to_excel(writer, sheet_name="Performance", index=False)
            assessment_df = pd.DataFrame([assessment])
            assessment_df["Developer"] = "Yosef Kinfe"
            assessment_df["Developer_Email"] = "Woyosef@yahoo.com"
            assessment_df["Report_Generated"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            assessment_df.to_excel(writer, sheet_name="Framework_Assessment", index=False)
        
        st.download_button(
            label="📥 Download MEL Report (Excel)",
            data=output.getvalue(),
            file_name=f"MEL_Report_{project_name}_{assessment_stage}_{selected_framework}_{datetime.now().strftime('%Y%m%d')}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        
        # LinkedIn Pitch with Developer Credit
        st.success("✅ Assessment complete! Copy below for LinkedIn:")
        st.code(f"""
🚀 Just built an #Automated #MEL system for #DAC #USAID #EU #UN frameworks!
✅ Project: {project_name}
✅ Stage: {assessment_stage}
✅ Framework: {selected_framework} → Score: {assessment['total_score_100']}/100 ({assessment['rating']})

Built by Yosef Kinfe | Contact: Woyosef@yahoo.com
🔐 DEMO MODE - Contact for enterprise deployment

#MonitoringAndEvaluation #LogFrame #DataDriven #InternationalDevelopment
        """)
    else:
        st.info("👈 Enter actual values and click 'Run Automated Assessment' in the sidebar.")

# Footer with Developer Credit
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: gray; padding: 10px;">
    <b>MEL Automation System v1.0</b><br>
    Developed by <b>Yosef Kinfe</b> | 📧 <a href="mailto:Woyosef@yahoo.com">Woyosef@yahoo.com</a><br>
    Supports LogFrame-based indicators | Traffic light + multi-criteria scoring
</div>
""", unsafe_allow_html=True)