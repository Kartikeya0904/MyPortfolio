import streamlit as st
import plotly.graph_objects as go
import pandas as pd

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Kartikeya Kothapally | ML Engineer",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed"
)

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True
if "proj_filter" not in st.session_state:
    st.session_state.proj_filter = "All"

# ─────────────────────────────────────────────
# REAL LINKS
# ─────────────────────────────────────────────
RESUME_LINK   = "https://drive.google.com/file/d/1hFuBDifnDGyyN8hVRLrlE88vlMzekLvJ/view?usp=sharing"
LINKEDIN_LINK = "https://www.linkedin.com/in/kartikeya-kothapally"
GITHUB_LINK   = "https://github.com/Kartikeya0904"
PROJ_RESEARCH = "https://github.com/Kartikeya0904/Research_Paper_Analyzer"
PROJ_CAPTION  = "https://github.com/Kartikeya0904/Image_Caption_Generator"
PROJ_MPOX     = "https://github.com/Kartikeya0904/Mpox_Detection"
# ⬇ Paste your cert Google Drive links here once shared:
CERT_IBM_LINK = "https://drive.google.com/file/d/1Yf0Mz430dlPLUozQMLGO3LuuGtf2bGNK/view?usp=sharing"
CERT_AWS_LINK = "https://drive.google.com/file/d/1ayRO6vFZLLfgqUhsujq5SgQOtkJ2v_Ne/view?usp=sharing"

# ─────────────────────────────────────────────
# CSS
# ─────────────────────────────────────────────
def get_css(dark):
    bg         = "#0a0e1a" if dark else "#f0f4ff"
    bg2        = "#111827" if dark else "#ffffff"
    bg3        = "#1a2235" if dark else "#e8eeff"
    text       = "#e2e8f0" if dark else "#1a202c"
    text_muted = "#94a3b8" if dark else "#64748b"
    accent     = "#38bdf8"
    accent2    = "#818cf8"
    accent3    = "#f472b6"
    border     = "rgba(56,189,248,0.18)" if dark else "rgba(99,102,241,0.18)"
    card_bg    = "rgba(17,24,39,0.85)"   if dark else "rgba(255,255,255,0.90)"
    glow       = "rgba(56,189,248,0.15)" if dark else "rgba(99,102,241,0.10)"
    return f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=Space+Mono:wght@400;700&family=Inter:wght@300;400;500&display=swap');
html,body,[class*="css"]{{font-family:'Inter',sans-serif;background-color:{bg};color:{text};}}
.stApp{{background-color:{bg};}}
.block-container{{padding:0 2rem 4rem 2rem;max-width:1200px;margin:auto;}}
#MainMenu,footer,header{{visibility:hidden;}}
.stDeployButton{{display:none;}}
::-webkit-scrollbar{{width:6px;}}
::-webkit-scrollbar-track{{background:{bg};}}
::-webkit-scrollbar-thumb{{background:{accent};border-radius:3px;}}

.nav-logo{{font-family:'Syne',sans-serif;font-weight:800;font-size:1.3rem;background:linear-gradient(135deg,{accent},{accent2});-webkit-background-clip:text;-webkit-text-fill-color:transparent;}}
.nav-links{{display:flex;gap:2rem;}}
.nav-links a{{color:{text_muted};text-decoration:none;font-size:0.85rem;font-weight:500;letter-spacing:0.05em;text-transform:uppercase;transition:color 0.3s;}}
.nav-links a:hover{{color:{accent};}}

.hero-section{{min-height:88vh;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:4rem 2rem;background:radial-gradient(ellipse 80% 60% at 50% 0%,{glow},transparent);}}
.hero-badge{{display:inline-flex;align-items:center;gap:0.5rem;background:{border};border:1px solid {border};border-radius:999px;padding:0.4rem 1.2rem;font-size:0.78rem;font-weight:600;letter-spacing:0.1em;text-transform:uppercase;color:{accent};margin-bottom:2rem;animation:fadeSlideDown 0.8s ease forwards;}}
.hero-badge::before{{content:'';width:8px;height:8px;background:{accent};border-radius:50%;animation:pulse 2s infinite;}}
.hero-name{{font-family:'Syne',sans-serif;font-size:clamp(3rem,8vw,6rem);font-weight:800;line-height:1.05;background:linear-gradient(135deg,{text} 0%,{accent} 50%,{accent2} 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;margin-bottom:1rem;animation:fadeSlideUp 0.8s ease 0.2s both;}}
.hero-title{{font-family:'Space Mono',monospace;font-size:clamp(1rem,2.5vw,1.3rem);color:{text_muted};margin-bottom:2rem;animation:fadeSlideUp 0.8s ease 0.4s both;}}
.hero-title span{{color:{accent};}}
.hero-desc{{max-width:600px;color:{text_muted};line-height:1.8;margin-bottom:3rem;animation:fadeSlideUp 0.8s ease 0.6s both;}}
.hero-btns{{display:flex;gap:1rem;flex-wrap:wrap;justify-content:center;animation:fadeSlideUp 0.8s ease 0.8s both;}}
.btn-primary{{display:inline-flex;align-items:center;gap:0.5rem;background:linear-gradient(135deg,{accent},{accent2});color:#0a0e1a;padding:0.85rem 2rem;border-radius:8px;font-weight:700;font-size:0.9rem;text-decoration:none;transition:all 0.3s;box-shadow:0 0 30px {glow};}}
.btn-primary:hover{{transform:translateY(-2px);box-shadow:0 0 50px {glow};}}
.btn-secondary{{display:inline-flex;align-items:center;gap:0.5rem;background:transparent;color:{text};border:1px solid {border};padding:0.85rem 2rem;border-radius:8px;font-weight:600;font-size:0.9rem;text-decoration:none;transition:all 0.3s;}}
.btn-secondary:hover{{border-color:{accent};color:{accent};background:{glow};}}
.stats-row{{display:flex;gap:2rem;justify-content:center;flex-wrap:wrap;margin-top:4rem;animation:fadeSlideUp 0.8s ease 1s both;}}
.stat-card{{text-align:center;padding:1.2rem 2rem;background:{card_bg};border:1px solid {border};border-radius:12px;backdrop-filter:blur(10px);min-width:120px;}}
.stat-num{{font-family:'Syne',sans-serif;font-size:2rem;font-weight:800;color:{accent};}}
.stat-label{{font-size:0.75rem;color:{text_muted};text-transform:uppercase;letter-spacing:0.08em;margin-top:0.2rem;}}

.section-header{{text-align:center;margin-bottom:3rem;}}
.section-tag{{font-family:'Space Mono',monospace;font-size:0.75rem;color:{accent};text-transform:uppercase;letter-spacing:0.15em;margin-bottom:0.75rem;}}
.section-title{{font-family:'Syne',sans-serif;font-size:clamp(1.8rem,4vw,2.8rem);font-weight:800;color:{text};line-height:1.2;}}
.section-line{{width:60px;height:3px;background:linear-gradient(90deg,{accent},{accent2});border-radius:2px;margin:1rem auto 0;}}
.section-divider{{border:none;border-top:1px solid {border};margin:5rem 0;}}

.card{{background:{card_bg};border:1px solid {border};border-radius:16px;padding:2rem;backdrop-filter:blur(10px);transition:all 0.3s;position:relative;overflow:hidden;height:100%;}}
.card::before{{content:'';position:absolute;top:0;left:0;right:0;height:2px;background:linear-gradient(90deg,{accent},{accent2},{accent3});opacity:0;transition:opacity 0.3s;}}
.card:hover{{transform:translateY(-4px);border-color:{accent};box-shadow:0 20px 60px {glow};}}
.card:hover::before{{opacity:1;}}
.card-company{{font-family:'Syne',sans-serif;font-size:1.2rem;font-weight:700;color:{text};margin-bottom:0.3rem;}}
.card-role{{font-size:0.9rem;color:{accent};font-weight:600;margin-bottom:0.3rem;}}
.card-meta{{font-size:0.78rem;color:{text_muted};font-family:'Space Mono',monospace;margin-bottom:1rem;}}
.card-bullet{{font-size:0.88rem;color:{text_muted};line-height:1.7;margin:0.3rem 0;padding-left:1rem;position:relative;}}
.card-bullet::before{{content:'▹';position:absolute;left:0;color:{accent};}}

.proj-card{{background:{card_bg};border:1px solid {border};border-radius:16px;padding:1.8rem;backdrop-filter:blur(10px);transition:all 0.3s;height:100%;}}
.proj-card:hover{{transform:translateY(-6px);border-color:{accent2};box-shadow:0 25px 70px rgba(129,140,248,0.15);}}
.proj-icon{{font-size:2rem;margin-bottom:1rem;display:inline-block;filter:drop-shadow(0 0 8px {accent});}}
.proj-title{{font-family:'Syne',sans-serif;font-size:1.15rem;font-weight:700;color:{text};margin-bottom:0.8rem;}}
.proj-desc{{font-size:0.85rem;color:{text_muted};line-height:1.7;margin-bottom:1.2rem;}}
.proj-tag{{display:inline-block;background:{'rgba(56,189,248,0.12)' if dark else 'rgba(99,102,241,0.10)'};border:1px solid {border};color:{accent};font-size:0.72rem;font-weight:600;padding:0.2rem 0.7rem;border-radius:999px;margin:0.2rem;letter-spacing:0.05em;}}
.proj-link{{display:inline-flex;align-items:center;gap:0.4rem;color:{accent};font-size:0.82rem;font-weight:600;text-decoration:none;margin-top:1rem;transition:gap 0.2s;}}
.proj-link:hover{{gap:0.7rem;}}

.skill-category{{font-family:'Space Mono',monospace;font-size:0.75rem;color:{accent};text-transform:uppercase;letter-spacing:0.1em;margin-bottom:0.8rem;}}
.skill-tag{{display:inline-block;background:{bg3};border:1px solid {border};color:{text};font-size:0.82rem;font-weight:500;padding:0.35rem 0.9rem;border-radius:8px;margin:0.25rem;transition:all 0.2s;cursor:default;}}
.skill-tag:hover{{background:{'rgba(56,189,248,0.15)' if dark else 'rgba(99,102,241,0.12)'};border-color:{accent};color:{accent};transform:scale(1.05);}}

.cert-card{{background:linear-gradient(135deg,{bg2},{bg3});border:1px solid {border};border-radius:16px;padding:1.8rem;transition:all 0.3s;position:relative;overflow:hidden;}}
.cert-card::after{{content:'🏆';position:absolute;right:1.5rem;top:1.5rem;font-size:2.5rem;opacity:0.12;}}
.cert-card:hover{{transform:translateY(-4px);border-color:{accent3};box-shadow:0 20px 60px rgba(244,114,182,0.12);}}
.cert-name{{font-family:'Syne',sans-serif;font-weight:700;font-size:1.05rem;color:{text};margin-bottom:0.6rem;}}
.cert-desc{{font-size:0.82rem;color:{text_muted};line-height:1.65;margin-bottom:1.2rem;}}
.cert-btn{{display:inline-flex;align-items:center;gap:0.5rem;background:transparent;border:1px solid {accent3};color:{accent3};padding:0.5rem 1.2rem;border-radius:8px;font-size:0.8rem;font-weight:600;text-decoration:none;transition:all 0.3s;}}
.cert-btn:hover{{background:rgba(244,114,182,0.1);}}
.cert-btn-dl{{display:inline-flex;align-items:center;gap:0.5rem;background:transparent;border:1px solid {accent};color:{accent};padding:0.5rem 1.2rem;border-radius:8px;font-size:0.8rem;font-weight:600;text-decoration:none;transition:all 0.3s;}}
.cert-btn-dl:hover{{background:rgba(56,189,248,0.1);}}

.contact-item{{display:flex;align-items:center;gap:1rem;padding:1rem 1.5rem;background:{card_bg};border:1px solid {border};border-radius:12px;margin-bottom:1rem;transition:all 0.3s;text-decoration:none;color:{text};}}
.contact-item:hover{{border-color:{accent};background:{glow};transform:translateX(6px);}}
.contact-icon{{font-size:1.3rem;}}
.contact-label{{font-size:0.75rem;color:{text_muted};text-transform:uppercase;letter-spacing:0.08em;}}
.contact-value{{font-size:0.9rem;font-weight:600;color:{text};margin-top:0.1rem;}}

.footer{{text-align:center;padding:3rem 2rem;border-top:1px solid {border};margin-top:5rem;color:{text_muted};font-size:0.82rem;}}
.footer span{{color:{accent};}}

@keyframes fadeSlideDown{{from{{opacity:0;transform:translateY(-20px);}}to{{opacity:1;transform:translateY(0);}}}}
@keyframes fadeSlideUp{{from{{opacity:0;transform:translateY(30px);}}to{{opacity:1;transform:translateY(0);}}}}
@keyframes pulse{{0%,100%{{opacity:1;transform:scale(1);}}50%{{opacity:0.5;transform:scale(1.4);}}}}

div[data-testid="stButton"] > button{{background:{card_bg} !important;border:1px solid {border} !important;color:{text} !important;border-radius:8px !important;font-family:'Space Mono',monospace !important;font-size:0.8rem !important;padding:0.5rem 1rem !important;transition:all 0.3s !important;}}
div[data-testid="stButton"] > button:hover{{border-color:#38bdf8 !important;color:#38bdf8 !important;}}
</style>"""

st.markdown(get_css(st.session_state.dark_mode), unsafe_allow_html=True)

dark       = st.session_state.dark_mode
text_muted = "#94a3b8" if dark else "#64748b"
bg_plot    = "#111827" if dark else "#ffffff"
text_color = "#e2e8f0" if dark else "#1a202c"
grid_color = "rgba(56,189,248,0.1)" if dark else "rgba(99,102,241,0.1)"

# ── NAVBAR ──────────────────────────────────
n1, n2, n3 = st.columns([2, 5, 1])
with n1:
    st.markdown('<div class="nav-logo">KK.</div>', unsafe_allow_html=True)
with n2:
    st.markdown('<div class="nav-links" style="justify-content:center;display:flex;"><a href="#about">About</a><a href="#experience">Experience</a><a href="#projects">Projects</a><a href="#skills">Skills</a><a href="#certifications">Certs</a><a href="#contact">Contact</a></div>', unsafe_allow_html=True)
with n3:
    if st.button("☀️" if dark else "🌙"):
        st.session_state.dark_mode = not dark
        st.rerun()
st.markdown("<hr style='border:none;border-top:1px solid rgba(56,189,248,0.1);margin:0 -2rem 0 -2rem'>", unsafe_allow_html=True)

# ── HERO ─────────────────────────────────────
st.markdown(f"""
<section id="about">
<div class="hero-section">
  <div class="hero-badge">🚀 Available for Opportunities</div>
  <div class="hero-name">Kartikeya<br>Kothapally</div>
  <div class="hero-title">Machine Learning Engineer &nbsp;/&nbsp; <span>Software Developer</span></div>
  <p class="hero-desc">Building intelligent systems at the intersection of ML and software engineering.
  Passionate about NLP, deep learning, and transforming data into impactful solutions.</p>
  <div class="hero-btns">
    <a href="mailto:kartikeyavk18@gmail.com" class="btn-primary">✉️ Get in Touch</a>
    <a href="{RESUME_LINK}" target="_blank" class="btn-secondary">⬇️ Resume</a>
    <a href="{LINKEDIN_LINK}" target="_blank" class="btn-secondary">💼 LinkedIn</a>
    <a href="{GITHUB_LINK}" target="_blank" class="btn-secondary">🐙 GitHub</a>
  </div>
  <div class="stats-row">
    <div class="stat-card"><div class="stat-num">3+</div><div class="stat-label">Projects</div></div>
    <div class="stat-card"><div class="stat-num">2</div><div class="stat-label">Internships</div></div>
    <div class="stat-card"><div class="stat-num">92.8%</div><div class="stat-label">Model Accuracy</div></div>
    <div class="stat-card"><div class="stat-num">8.90</div><div class="stat-label">CGPA</div></div>
  </div>
</div>
</section>
""", unsafe_allow_html=True)
st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# ── EXPERIENCE ───────────────────────────────
st.markdown('<section id="experience">', unsafe_allow_html=True)
st.markdown('<div class="section-header"><div class="section-tag">// Work History</div><div class="section-title">Work Experience</div><div class="section-line"></div></div>', unsafe_allow_html=True)
e1, e2 = st.columns(2, gap="large")
with e1:
    st.markdown("""
    <div class="card">
      <div class="card-company">Axxela Research & Analytics</div>
      <div class="card-role">Trainee Analyst</div>
      <div class="card-meta">📍 Bengaluru, India &nbsp;|&nbsp; 🗓 Jan 2026 – Jun 2026</div>
      <p class="card-bullet">Analyzed SONIA (UK interest rate) market data to support trading strategies by tracking price movement, liquidity and macroeconomic indicators.</p>
      <p class="card-bullet">Used Python for data cleaning, preprocessing and exploratory data analysis on historical datasets.</p>
      <p class="card-bullet">Applied Machine learning techniques for time-series analysis to study interest rate patterns under senior analyst guidance.</p>
      <p class="card-bullet">Utilized basic NLP methods to analyze financial news and reports for market insight.</p>
    </div>""", unsafe_allow_html=True)
with e2:
    st.markdown("""
    <div class="card">
      <div class="card-company">Intandemly Technologies</div>
      <div class="card-role">SDE ML Intern</div>
      <div class="card-meta">📍 Hyderabad, India &nbsp;|&nbsp; 🗓 June 2024 – July 2024</div>
      <p class="card-bullet">Developed and optimized machine learning models through preprocessing, feature engineering and hyperparameter tuning.</p>
      <p class="card-bullet">Performed data analysis and visualization in Python to improve model performance.</p>
      <p class="card-bullet">Worked in an Agile team to deploy scalable AI/ML solutions.</p>
    </div>""", unsafe_allow_html=True)
st.markdown('</section>', unsafe_allow_html=True)
st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# ── PROJECTS ─────────────────────────────────
st.markdown('<section id="projects">', unsafe_allow_html=True)
st.markdown('<div class="section-header"><div class="section-tag">// Portfolio</div><div class="section-title">Featured Projects</div><div class="section-line"></div></div>', unsafe_allow_html=True)

fc1, fc2, fc3, fc4, _ = st.columns([1,1,1.3,1.3,2])
with fc1:
    if st.button("🔎 All"):            st.session_state.proj_filter = "All";            st.rerun()
with fc2:
    if st.button("💬 NLP"):            st.session_state.proj_filter = "NLP";            st.rerun()
with fc3:
    if st.button("🧠 Deep Learning"):  st.session_state.proj_filter = "Deep Learning";  st.rerun()
with fc4:
    if st.button("👁️ Vision"):         st.session_state.proj_filter = "Computer Vision"; st.rerun()

projects = [
    {"icon":"🔬","title":"Research Paper Analyzer",
     "desc":"Full-stack NLP web application to generate research summaries, extract insights, and provide chatbot-based Q&A. Integrated REST APIs for automated research retrieval and text analysis.",
     "tags":["NLP","Full Stack","REST APIs","Chatbot","Python"],"categories":["All","NLP"],"link":PROJ_RESEARCH},
    {"icon":"🖼️","title":"Image Caption Generator",
     "desc":"Built a CNN-RNN deep learning model for automatic image caption generation. Evaluated performance using BLEU score metrics to ensure accuracy and quality of generated captions.",
     "tags":["Deep Learning","CNN","RNN","BLEU Score"],"categories":["All","Deep Learning","Computer Vision"],"link":PROJ_CAPTION},
    {"icon":"🩺","title":"MPOX & Skin Disease Detection",
     "desc":"Deep learning classification model for multiple skin diseases achieving 92.8% accuracy through optimized preprocessing and model tuning for medical image analysis.",
     "tags":["Deep Learning","CNN","Computer Vision","92.8% Acc"],"categories":["All","Deep Learning","Computer Vision"],"link":PROJ_MPOX},
]

filtered = [p for p in projects if st.session_state.proj_filter in p["categories"]]
p_cols = st.columns(len(filtered), gap="large")
for col, proj in zip(p_cols, filtered):
    with col:
        tags_html = "".join(f'<span class="proj-tag">{t}</span>' for t in proj["tags"])
        st.markdown(f"""
        <div class="proj-card">
          <div class="proj-icon">{proj["icon"]}</div>
          <div class="proj-title">{proj["title"]}</div>
          <p class="proj-desc">{proj["desc"]}</p>
          <div>{tags_html}</div>
          <a href="{proj["link"]}" class="proj-link" target="_blank">View on GitHub →</a>
        </div>""", unsafe_allow_html=True)
st.markdown('</section>', unsafe_allow_html=True)
st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# ── SKILLS ───────────────────────────────────
st.markdown('<section id="skills">', unsafe_allow_html=True)
st.markdown('<div class="section-header"><div class="section-tag">// Technical Arsenal</div><div class="section-title">Skills & Technologies</div><div class="section-line"></div></div>', unsafe_allow_html=True)

s1, s2 = st.columns([1,1], gap="large")
with s1:
    cats = ["Python","Machine Learning","Deep Learning","NLP","Data Analysis","Software Eng."]
    vals = [95, 85, 82, 78, 88, 80]
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=vals+[vals[0]], theta=cats+[cats[0]], fill='toself',
        line=dict(color='#38bdf8',width=2.5), fillcolor='rgba(56,189,248,0.15)',
        marker=dict(size=7,color='#38bdf8'),
    ))
    fig.update_layout(
        polar=dict(bgcolor='rgba(0,0,0,0)',
            radialaxis=dict(visible=True,range=[0,100],tickfont=dict(color=text_color,size=10),gridcolor=grid_color,linecolor=grid_color),
            angularaxis=dict(tickfont=dict(color=text_color,size=11,family='Space Mono'),gridcolor=grid_color,linecolor=grid_color)),
        paper_bgcolor=bg_plot,plot_bgcolor=bg_plot,font=dict(color=text_color),
        margin=dict(t=40,b=40,l=40,r=40),height=380,showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

with s2:
    skills_data = {
        "Programming Languages":  ["Python","Java","JavaScript","SQL"],
        "Frameworks & Libraries": ["React.js","Flask","TensorFlow","PyTorch","Scikit-Learn"],
        "Machine Learning":       ["Supervised Learning","Unsupervised Learning","Deep Learning","NLP","Transformers"],
        "Data Analysis":          ["Pandas","NumPy","EDA","Matplotlib","Seaborn","Power BI"],
        "Software Engineering":   ["OOP","DSA","REST APIs","Agile","AWS","CI/CD Pipelines"],
    }
    for cat, skills in skills_data.items():
        tags = "".join(f'<span class="skill-tag">{s}</span>' for s in skills)
        st.markdown(f'<div style="margin-bottom:1.5rem;"><div class="skill-category">{cat}</div><div>{tags}</div></div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
bar_df = pd.DataFrame({
    "Skill":       ["Python","TensorFlow/PyTorch","Scikit-Learn","React.js","Flask","Pandas/NumPy","Power BI","AWS"],
    "Proficiency": [95, 82, 85, 75, 80, 88, 72, 70]
})
fig2 = go.Figure(go.Bar(
    x=bar_df["Proficiency"], y=bar_df["Skill"], orientation='h',
    marker=dict(color=bar_df["Proficiency"],colorscale=[[0,'#818cf8'],[0.5,'#38bdf8'],[1,'#f472b6']],showscale=False),
    text=bar_df["Proficiency"].astype(str)+"%", textposition='outside',
    textfont=dict(color=text_color,size=11),
))
fig2.update_layout(
    paper_bgcolor=bg_plot,plot_bgcolor=bg_plot,font=dict(color=text_color,family='Space Mono'),
    xaxis=dict(range=[0,108],gridcolor=grid_color,showgrid=True,zeroline=False,tickfont=dict(color=text_color)),
    yaxis=dict(gridcolor='rgba(0,0,0,0)',tickfont=dict(color=text_color,size=12)),
    margin=dict(t=40,b=20,l=10,r=70),height=330,bargap=0.3,
    title=dict(text="Proficiency Levels",font=dict(color=text_color,size=14,family='Syne'),x=0.5),
)
st.plotly_chart(fig2, use_container_width=True)
st.markdown('</section>', unsafe_allow_html=True)
st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# ── EDUCATION ────────────────────────────────
st.markdown('<div class="section-header"><div class="section-tag">// Academic Background</div><div class="section-title">Education</div><div class="section-line"></div></div>', unsafe_allow_html=True)
edu_cols = st.columns(3, gap="large")
edu_items = [
    ("🎓","Vellore Institute of Technology","B.Tech in Computer Science & Engineering","CGPA: 8.90","July 2026","Amaravati, India"),
    ("📘","Fiitjee Junior College","Intermediate – Maths, Physics, Chemistry","Score: 95%","June 2022","Hyderabad, India"),
    ("🏫","St Paul's High School","Secondary School Education","Score: 10 CGPA","May 2020","Hyderabad, India"),
]
for col, (emoji, school, degree, score, year, loc) in zip(edu_cols, edu_items):
    with col:
        st.markdown(f"""
        <div class="card" style="text-align:center;">
          <div style="font-size:2.5rem;margin-bottom:1rem;">{emoji}</div>
          <div class="card-company">{school}</div>
          <div style="font-size:0.83rem;color:{text_muted};margin:0.4rem 0;">{degree}</div>
          <div style="font-size:0.88rem;color:#38bdf8;font-weight:700;margin:0.3rem 0;">{score}</div>
          <div style="font-size:0.75rem;color:{text_muted};">📍 {loc}</div>
          <div style="font-size:0.78rem;font-family:'Space Mono',monospace;color:#38bdf8;margin-top:0.5rem;">🗓 {year}</div>
        </div>""", unsafe_allow_html=True)
st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# ── CERTIFICATIONS ───────────────────────────
st.markdown('<section id="certifications">', unsafe_allow_html=True)
st.markdown('<div class="section-header"><div class="section-tag">// Achievements</div><div class="section-title">Certifications</div><div class="section-line"></div></div>', unsafe_allow_html=True)
cc1, cc2 = st.columns(2, gap="large")
certs = [
    {"badge":"🔵","name":"IBM DevOps Fundamentals","issuer":"IBM",
     "desc":"Gained foundational knowledge of DevOps practices including CI/CD pipelines, version control, automation, and collaboration between development and operations teams to improve software delivery efficiency.",
     "view":CERT_IBM_LINK,"dl":CERT_IBM_LINK},
    {"badge":"🟠","name":"AWS Cloud Foundations","issuer":"Amazon Web Services",
     "desc":"Developed a strong understanding of AWS cloud concepts, core services, security best practices, pricing models, and cloud architecture principles for scalable application deployment.",
     "view":CERT_AWS_LINK,"dl":CERT_AWS_LINK},
]
for col, c in zip([cc1, cc2], certs):
    with col:
        st.markdown(f"""
        <div class="cert-card">
          <div style="display:flex;align-items:center;gap:0.75rem;margin-bottom:1rem;">
            <span style="font-size:1.8rem;">{c["badge"]}</span>
            <div>
              <div class="cert-name">{c["name"]}</div>
              <div style="font-size:0.75rem;color:#818cf8;font-weight:600;">{c["issuer"]}</div>
            </div>
          </div>
          <p class="cert-desc">{c["desc"]}</p>
          <div style="display:flex;gap:0.75rem;flex-wrap:wrap;">
            <a href="{c["view"]}" target="_blank" class="cert-btn">👁️ View Certificate</a>
            <a href="{c["dl"]}" target="_blank" class="cert-btn-dl">⬇️ Download</a>
          </div>
        </div>""", unsafe_allow_html=True)
st.markdown('</section>', unsafe_allow_html=True)
st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

# ── CONTACT ──────────────────────────────────
st.markdown('<section id="contact">', unsafe_allow_html=True)
st.markdown('<div class="section-header"><div class="section-tag">// Let\'s Connect</div><div class="section-title">Get In Touch</div><div class="section-line"></div></div>', unsafe_allow_html=True)
_, cmid, _ = st.columns([1,2,1])
with cmid:
    st.markdown(f"""
    <a href="mailto:kartikeyavk18@gmail.com" class="contact-item">
      <span class="contact-icon">✉️</span>
      <div><div class="contact-label">Email</div><div class="contact-value">kartikeyavk18@gmail.com</div></div>
    </a>
    <a href="tel:+919100015871" class="contact-item">
      <span class="contact-icon">📱</span>
      <div><div class="contact-label">Phone</div><div class="contact-value">+91 9100015871</div></div>
    </a>
    <a href="{LINKEDIN_LINK}" target="_blank" class="contact-item">
      <span class="contact-icon">💼</span>
      <div><div class="contact-label">LinkedIn</div><div class="contact-value">Kartikeya Kothapally</div></div>
    </a>
    <a href="{GITHUB_LINK}" target="_blank" class="contact-item">
      <span class="contact-icon">🐙</span>
      <div><div class="contact-label">GitHub</div><div class="contact-value">Kartikeya0904</div></div>
    </a>
    <div class="contact-item" style="cursor:default;">
      <span class="contact-icon">📍</span>
      <div><div class="contact-label">Location</div><div class="contact-value">Hyderabad, India</div></div>
    </div>""", unsafe_allow_html=True)
st.markdown('</section>', unsafe_allow_html=True)

# ── FOOTER ───────────────────────────────────
st.markdown(f"""
<div class="footer">
  Designed & Built with <span>♥</span> by <span>Kartikeya Kothapally</span> &nbsp;·&nbsp; Made with Streamlit &nbsp;·&nbsp; 2026<br><br>
  <a href="{GITHUB_LINK}" target="_blank" style="color:#38bdf8;text-decoration:none;margin:0 1rem;">GitHub</a>
  <a href="{LINKEDIN_LINK}" target="_blank" style="color:#38bdf8;text-decoration:none;margin:0 1rem;">LinkedIn</a>
  <a href="mailto:kartikeyavk18@gmail.com" style="color:#38bdf8;text-decoration:none;margin:0 1rem;">Email</a>
</div>""", unsafe_allow_html=True)
