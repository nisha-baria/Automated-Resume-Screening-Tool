import streamlit as st
import pandas as pd
import plotly.express as px
from src.engine import deep_analyze
from src.utils import extract_contact, generate_csv_link

# Page Configuration
st.set_page_config(page_title="AI Talent Zenith 11.0", layout="wide", page_icon="🧠")

# --- Premium UI & Overlap Fix Styling ---
st.markdown("""
    <style>
    .main { background: #0d1117; color: #c9d1d9; }
    
    /* Overlap Fix for Columns */
    [data-testid="column"] {
        padding: 15px;
        background: rgba(255, 255, 255, 0.02);
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        margin: 5px;
    }

    .glass-metric {
        text-align: center;
        padding: 10px;
    }

    .dna-tag {
        display: inline-block;
        background: #23863620;
        color: #3fb950;
        border: 1px solid #238636;
        padding: 3px 10px;
        border-radius: 15px;
        font-size: 11px;
        margin: 4px 2px;
        font-weight: bold;
    }

    .profile-card {
        background: #161b22;
        border: 1px solid #30363d;
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 15px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Header ---
st.title("🧠 AI Talent Zenith 11.0: Neural Nexus")
st.markdown("##### Next-Gen Talent Acquisition Platform")

# --- Sidebar ---
with st.sidebar:
    st.header("⚙️ System Control")
    st.info("Analysis Engine: Semantic Pulse v11")
    st.divider()

# --- File Upload ---
files = st.file_uploader("📥 Ingest Candidate Dossiers (TXT)", type=['txt'], accept_multiple_files=True)

if st.button("🧬 Activate Neural Scan"):
    if not files:
        st.warning("Please upload candidate data.")
    else:
        results = []
        for f in files:
            content = f.read().decode("utf-8")
            score, skills, traits = deep_analyze(content)
            email = extract_contact(content)
            
            results.append({
                "Name": f.name.replace(".txt", ""),
                "Score": score,
                "Skills": skills,
                "Traits": traits,
                "Contact": email,
                "Verdict": "Elite Hire" if score > 70 else ("Specialist" if score > 40 else "Review Required")
            })

        df = pd.DataFrame(results).sort_values("Score", ascending=False)

        # --- Metrics Dashboard ---
        c1, c2, c3 = st.columns(3, gap="large")
        with c1:
            st.markdown('<div class="glass-metric"><h4>Total Screened</h4></div>', unsafe_allow_html=True)
            st.metric("", len(df))
        with c2:
            st.markdown('<div class="glass-metric"><h4>Peak Neural Fit</h4></div>', unsafe_allow_html=True)
            st.metric("", f"{df['Score'].max()}%")
        with c3:
            st.markdown('<div class="glass-metric"><h4>Mean Talent Score</h4></div>', unsafe_allow_html=True)
            st.metric("", f"{int(df['Score'].mean())}%")

        tabs = st.tabs(["📊 Performance Matrix", "🔍 Neural Profiling", "🌐 Batch Ecosystem"])

        with tabs[0]:
            fig = px.bar(df, x="Score", y="Name", orientation='h', color="Score", 
                         color_continuous_scale='Viridis', template="plotly_dark", text_auto=True)
            st.plotly_chart(fig, use_container_width=True)
            st.markdown(generate_csv_link(df), unsafe_allow_html=True)

        with tabs[1]:
            for _, row in df.iterrows():
                st.markdown(f"""
                <div class="profile-card">
                    <div style="display:flex; justify-content:space-between; align-items:center;">
                        <h3 style="color:#58a6ff; margin:0;">👤 {row['Name']}</h3>
                        <h2 style="margin:0; color:#3fb950;">{row['Score']}%</h2>
                    </div>
                    <p style="font-size:12px; color:#8b949e;">📧 {row['Contact']} | <b>Verdict:</b> {row['Verdict']}</p>
                    <div style="margin:10px 0;">
                        {''.join([f'<span class="dna-tag">{t}</span>' for t in row['Traits']])}
                    </div>
                    <p style="font-size:13px;"><b>Tech Stack:</b> {', '.join(row['Skills'])}</p>
                </div>
                """, unsafe_allow_html=True)

        with tabs[2]:
            st.markdown("### 🧬 Batch Technical Topology")
            all_s = [s for sub in df['Skills'] for s in sub]
            if all_s:
                s_df = pd.Series(all_s).value_counts().reset_index()
                s_df.columns = ['Skill', 'Count']
                fig_radar = px.line_polar(s_df, r='Count', theta='Skill', line_close=True, template="plotly_dark")
                fig_radar.update_traces(fill='toself', line_color='#58a6ff')
                st.plotly_chart(fig_radar, use_container_width=True)