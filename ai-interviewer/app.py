import streamlit as st
import streamlit.components.v1 as components
import time

from ai_helpers import make_questions, score_interview
from avatar import create_interviewer, get_minutes_left, get_conversation_text
from utils import clean_one_line, read_resume


LANDING_HTML = r"""
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
:root{--blue:#2563eb;--navy:#0f172a;--slate:#64748b;--line:#e2e8f0;--soft:#f8fafc}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;color:var(--navy);font:15px/1.65 "Manrope",Arial,sans-serif}
a{color:inherit;text-decoration:none}.container{width:min(1120px,calc(100% - 40px));margin:auto}
.nav{height:70px;border-bottom:1px solid var(--line);position:sticky;top:0;background:#ffffffed;z-index:5}
.nav-inner{height:100%;display:flex;align-items:center;justify-content:space-between}
.brand{font-size:18px;font-weight:800}.brand-mark{display:inline-grid;place-items:center;width:34px;height:34px;margin-right:8px;border-radius:9px;background:var(--blue);color:white}
.nav-links,.nav-actions,.actions{display:flex;align-items:center;gap:22px}.nav-links{font-size:13px;font-weight:700;color:#475569}
.button{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 18px;border:1px solid var(--line);border-radius:8px;background:white;font-weight:700;cursor:pointer}
.primary{background:var(--blue);border-color:var(--blue);color:white;box-shadow:0 8px 20px #2563eb2e}
.hero{background:linear-gradient(180deg,#fff,#f8fbff);padding:75px 0 90px}
.hero-grid{display:grid;grid-template-columns:1fr 1fr;gap:60px;align-items:center}
.badge{display:inline-block;padding:6px 11px;border:1px solid #dbeafe;border-radius:30px;color:#315b91;background:#f8fbff;font-size:11px;font-weight:800;letter-spacing:.07em}
h1{font-size:clamp(42px,5.4vw,64px);line-height:1.04;letter-spacing:-2.8px;margin:20px 0}
h1 span{color:var(--blue)}.lead{max-width:570px;color:var(--slate);font-size:17px}
.actions{margin-top:24px;gap:10px}.support{color:#94a3b8;font-size:12px}
.preview{border:1px solid #dbe3ef;border-radius:15px;background:white;padding:13px;box-shadow:0 25px 65px #0f172a21}
.preview-head{display:flex;justify-content:space-between;padding:8px 4px 14px;font-size:12px;font-weight:700}
.video-row{display:grid;grid-template-columns:1fr 1fr;gap:9px}.video{height:190px;border-radius:9px;background:linear-gradient(145deg,#1e293b,#0f172a);position:relative}
.video.candidate{background:linear-gradient(145deg,#cbd5e1,#64748b)}
.person{position:absolute;left:50%;top:46px;transform:translateX(-50%);width:60px;height:60px;border-radius:50%;background:#bfdbfe;box-shadow:0 60px 0 20px #334155}
.candidate .person{background:#e2e8f0;box-shadow:0 60px 0 20px #64748b}
.label{position:absolute;bottom:8px;left:8px;padding:3px 6px;border-radius:4px;background:#0f172ac9;color:white;font-size:10px}
.question{margin-top:10px;padding:13px;border:1px solid var(--line);border-radius:8px;font-size:13px;font-weight:700}
.question small{display:block;color:var(--blue);font-size:10px}
.strip{border-block:1px solid var(--line);padding:23px 0}.values{display:grid;grid-template-columns:repeat(4,1fr);text-align:center;font-size:13px;font-weight:700}
.section{padding:82px 0}.alt{background:var(--soft)}.section-head{max-width:700px;margin:0 auto 38px;text-align:center}
h2{font-size:clamp(30px,4vw,43px);line-height:1.15;letter-spacing:-1.5px;margin:0 0 12px}.section-head p,.card p,.step p{color:var(--slate)}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:17px}.card{padding:25px;border:1px solid var(--line);border-radius:12px;background:white}
.card h3,.step h3{margin:0 0 8px;font-size:18px}.icon{display:grid;place-items:center;width:42px;height:42px;margin-bottom:17px;border-radius:10px;background:#eff6ff;color:var(--blue);font-size:20px}
.process{counter-reset:steps}.step{text-align:center}.step-number{display:grid;place-items:center;width:76px;height:76px;margin:0 auto 20px;border-radius:50%;background:var(--blue);color:white;font-weight:800;font-size:20px}
.dashboard{max-width:780px;margin:auto;padding:22px;border:1px solid var(--line);border-radius:14px;background:white;box-shadow:0 18px 45px #0f172a12}
.metrics{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:16px 0}.metric{padding:14px;border:1px solid var(--line);border-radius:8px}
.metric strong{display:block;color:var(--blue);font-size:22px}.metric span{color:var(--slate);font-size:12px}
.cta{padding:68px 20px;text-align:center;color:white;background:linear-gradient(120deg,#1d4ed8,#3b82f6);border-radius:16px}
.cta h2{max-width:720px;margin:0 auto 15px}.cta p{color:#dbeafe}.cta .primary{background:white;color:#1d4ed8;border-color:white}
footer{padding:30px 0;border-top:1px solid var(--line);color:var(--slate);font-size:12px}
.menu{display:none}
@media(max-width:760px){.hero-grid{grid-template-columns:1fr;gap:35px}.nav-links{display:none;position:absolute;top:62px;left:14px;right:14px;padding:14px;border:1px solid var(--line);border-radius:10px;background:white;box-shadow:0 12px 30px #0f172a18;flex-direction:column;align-items:stretch}.nav-actions .button{display:none}.nav-actions .menu{display:inline-flex}.values{grid-template-columns:1fr 1fr;gap:15px}.grid3{grid-template-columns:1fr}.section{padding:60px 0}.video{height:145px}.metrics{grid-template-columns:1fr}}
</style>
</head>
<body>
<header class="nav"><div class="container nav-inner">
<a class="brand" href="#home"><span class="brand-mark">AI</span>AI Interviewer</a>
<nav class="nav-links"><a href="#home">Home</a><a href="#how">How it works</a><a href="#features">Features</a><a href="#why">Why AI Interviewer</a></nav>
<div class="nav-actions"><button class="button interview-link">Practice Now</button><button class="button primary demo-link">Try Demo →</button><button class="button menu" onclick="document.querySelector('.nav-links').style.display='flex'">Menu</button></div>
</div></header>
<main>
<section class="hero" id="home"><div class="container hero-grid">
<div><span class="badge">AI-POWERED MOCK INTERVIEWS</span>
<h1>Your Next Opportunity Starts With <span>One Interview.</span></h1>
<p class="lead">Practice smarter, prepare better, and discover what you're missing. Get personalized interview questions based on your resume and target role, then receive actionable feedback.</p>
<div class="actions"><button class="button primary interview-link">Start Practising →</button><button class="button demo-link">Try Demo</button></div>
<p class="support">Focused practice. Personalized feedback. A clearer path to your next opportunity.</p></div>
<div class="preview"><div class="preview-head"><span>Priya &nbsp;·&nbsp; AI Interviewer</span><span>04:32</span></div>
<div class="video-row"><div class="video"><span class="person"></span><span class="label">Priya · Interviewer</span></div><div class="video candidate"><span class="person"></span><span class="label">Candidate</span></div></div>
<div class="question"><small>QUESTION 2 OF 3</small>Tell me about a challenging project you've worked on.</div></div>
</div></section>
<div class="strip"><div class="container values"><span>Resume-Based Questions</span><span>Video &amp; Text Interviews</span><span>Instant AI Feedback</span><span>Personalized Project Ideas</span></div></div>
<section class="section" id="why"><div class="container"><div class="section-head"><h2>Interview Preparation Shouldn't Feel Like Guesswork.</h2><p>Practice relevant questions, identify your skill gaps, and get clear next steps to prepare for your target role.</p></div>
<div class="grid3"><article class="card"><div class="icon">◉</div><h3>Realistic Practice</h3><p>Practice answering questions in a focused video or text interview.</p></article><article class="card"><div class="icon">⌕</div><h3>Understand Skill Gaps</h3><p>See how your resume matches the role and what skills could strengthen it.</p></article><article class="card"><div class="icon">↗</div><h3>Know What to Do Next</h3><p>Get specific answer feedback and one practical project recommendation.</p></article></div>
</div></section>
<section class="section alt" id="how"><div class="container"><div class="section-head"><h2>From Resume to Interview-Ready in Three Steps.</h2><p>A simple, personalized practice session built around your experience and career goals.</p></div>
<div class="grid3 process"><article class="step"><div class="step-number">01</div><h3>Start with your resume</h3><p>Enter your name and target role, then upload your resume PDF.</p></article><article class="step"><div class="step-number">02</div><h3>Meet your AI interviewer</h3><p>Answer three personalized questions by video or text.</p></article><article class="step"><div class="step-number">03</div><h3>Discover how to improve</h3><p>Review your scorecard, missing skills, and recommended project.</p></article></div>
</div></section>
<section class="section" id="features"><div class="container"><div class="section-head"><h2>Everything You Need to Prepare With Confidence.</h2><p>More than generic questions: get a personalized practice experience and useful feedback.</p></div>
<div class="grid3"><article class="card"><div class="icon">▤</div><h3>Resume-Based Personalization</h3><p>Questions tailored to your experience and career direction.</p></article><article class="card"><div class="icon">▣</div><h3>Video &amp; Text Modes</h3><p>Choose the format that works for you and practice at your own pace.</p></article><article class="card"><div class="icon">✓</div><h3>Answer-by-Answer Feedback</h3><p>Understand what worked and what you can improve for each answer.</p></article><article class="card"><div class="icon">⌕</div><h3>Missing Skills</h3><p>Identify skills to build for the role you want.</p></article><article class="card"><div class="icon">★</div><h3>Project Recommendation</h3><p>Get a practical project idea to strengthen your portfolio.</p></article><article class="card"><div class="icon">◷</div><h3>Quick Practice</h3><p>A short, focused session designed to fit into your day.</p></article></div>
</div></section>
<section class="section alt"><div class="container"><div class="section-head"><h2>Turn Practice Into a Clear Plan.</h2><p>Your scorecard summarizes interview performance and gives you actionable ways to improve.</p></div>
<div class="dashboard"><strong>Sample scorecard · Demo data</strong><div class="metrics"><div class="metric"><span>Interview score</span><strong>85 / 100</strong></div><div class="metric"><span>Resume fit</span><strong>78%</strong></div><div class="metric"><span>Questions reviewed</span><strong>3</strong></div></div><div class="card"><strong>Recommended next step</strong><p>Build a small role-relevant project to practice a missing skill and add measurable results to your resume.</p></div></div>
</div></section>
<section class="section" id="start"><div class="container"><div class="cta"><h2>Your Next Interview Could Be Your Best One Yet.</h2><p>Start practicing, discover your gaps, and take the next step toward becoming job-ready.</p><button class="button primary interview-link">Start Your Interview →</button><p class="support">No account required. Upload your resume and begin when you're ready.</p></div></div></section>
</main>
<footer><div class="container">© 2026 AI Interviewer · Practice smarter. Interview better. Grow faster.</div></footer>
<script>
function startInterview(){const url=new URL(window.top.location.href);url.searchParams.set('start','1');window.open(url.toString(),'_blank','noopener,noreferrer')}
document.querySelectorAll('.interview-link,.demo-link').forEach(button=>button.addEventListener('click',startInterview));
</script>
</body></html>
"""


# Render the marketing page and connect its calls to action to the interview flow.
def render_landing():
    st.markdown(
        """
        <style>
        [data-testid="stAppViewContainer"] > .main { padding: 0; }
        [data-testid="stMainBlockContainer"] { max-width: none; padding: 0; }
        [data-testid="stHeader"], [data-testid="stToolbar"] { display: none; }
        .block-container { padding: 0 !important; max-width: none !important; }
        </style>
        """,
        unsafe_allow_html=True,
    )
    components.html(LANDING_HTML, height=4400, scrolling=True)


st.set_page_config(page_title="AI Interviewer", layout="centered")


# Initialize all values kept in this browser session.
def init_session():
    if "step" not in st.session_state:
        st.session_state.step = "landing"
    if "chat" not in st.session_state:
        st.session_state.chat = []
    if "prompt_ids" not in st.session_state:
        st.session_state.prompt_ids = []
    if "displayed_chat_count" not in st.session_state:
        st.session_state.displayed_chat_count = 0
    for key in (
        "name", "role", "resume_text", "questions", "mode", "agent_id",
        "answers", "conversation_text", "result", "minutes_left",
    ):
        if key not in st.session_state:
            st.session_state[key] = None


# Clear the browser-session values and return to the welcome screen.
def reset_session():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    st.session_state.step = "name"
    st.rerun()


# Show saved chat bubbles from earlier screens.
def show_chat():
    for index, message in enumerate(st.session_state.chat):
        if message["who"] == "assistant":
            with st.chat_message(
                "assistant",
                avatar=(
                    "https://images.unsplash.com/"
                    "photo-1580489944761-15a19d654956?auto=format&fit=crop&w=96&h=96&q=80"
                ),
            ):
                if index >= st.session_state.displayed_chat_count:
                    st.caption("Priya is typing...")
                    time.sleep(1.3)
                st.caption("Priya")
                st.write(message["text"])
        else:
            st.chat_message("user").write(message["text"])
        st.session_state.displayed_chat_count = index + 1


# Add an assistant prompt once so chat history survives screen reruns.
def ensure_priya_prompt(prompt_id, text):
    if prompt_id not in st.session_state.prompt_ids:
        st.session_state.prompt_ids.append(prompt_id)
        st.session_state.chat.append({"who": "assistant", "text": text})


# Apply the landing page's blue, white, and Manrope styling to the app screens.
def apply_app_styles():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');
        :root { color-scheme: light; }
        html, body, [data-testid="stAppViewContainer"], .stApp {
            background: #ffffff;
            color: #0f172a;
            font-family: "Manrope", Arial, sans-serif;
        }
        [data-testid="stSidebar"] { display: none; }
        [data-testid="stHeader"] { background: transparent; }
        [data-testid="stMainBlockContainer"], .block-container {
            max-width: 860px;
            padding-top: 1rem;
        }
        [data-testid="stChatMessage"] {
            border: 1px solid #e2e8f0;
            border-radius: 14px;
            background: #f8fafc;
            padding: 1rem 1.15rem;
            margin: .55rem 0;
        }
        [data-testid="stChatMessage"] p { color: #0f172a; }
        [data-testid="stChatInput"] { border-color: #cbd5e1; }
        [data-testid="stMetric"], [data-testid="stExpander"] {
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            background: #ffffff;
        }
        [data-testid="stFileUploaderDropzone"] {
            border-color: #bfdbfe;
            border-radius: 12px;
            background: #f8fafc;
        }
        [data-testid="stTextArea"] textarea {
            border-color: #cbd5e1;
            border-radius: 9px;
            background: white;
        }
        [data-testid="stAlert"] { border-radius: 10px; }
        div.stButton > button, div[data-testid="stLinkButton"] a {
            border-radius: 9px;
            font-family: "Manrope", Arial, sans-serif;
            font-weight: 700;
        }
        div.stButton > button[kind="primary"] {
            background: #2563eb;
            border-color: #2563eb;
        }
        .app-topbar {
            display: flex;
            align-items: center;
            gap: 11px;
            min-height: 46px;
            color: #0f172a;
            font-weight: 800;
            font-size: 16px;
        }
        .app-topbar-mark {
            display: inline-grid;
            place-items: center;
            width: 34px;
            height: 34px;
            border-radius: 9px;
            color: white;
            background: #2563eb;
            font-size: 12px;
            letter-spacing: .04em;
        }
        .app-topbar-caption {
            margin-left: 3px;
            color: #94a3b8;
            font-size: 11px;
            font-weight: 600;
        }
        hr { border-color: #e2e8f0; }
        </style>
        """,
        unsafe_allow_html=True,
    )


# Show the app brand and the session restart action in a compact top bar.
def show_topbar():
    brand, action = st.columns([5, 1])
    brand.markdown(
        '<div class="app-topbar"><span class="app-topbar-mark">AI</span>'
        '<span>AI Interviewer</span><span class="app-topbar-caption">Practice with Priya</span></div>',
        unsafe_allow_html=True,
    )
    if st.session_state.step not in ("name", "landing"):
        if action.button("Start over", use_container_width=True):
            reset_session()
    st.divider()


# Render the welcome and free-minutes line.
def show_name_screen():
    st.title("AI Interviewer")
    st.write("Practise a real interview with an AI video interviewer. It takes about 5 minutes.")
    if "minutes_left" not in st.session_state or st.session_state.minutes_left is None and "minutes_checked" not in st.session_state:
        st.caption("Checking free avatar minutes...")
        with st.spinner("Checking free avatar minutes..."):
            from avatar import get_minutes_left
            st.session_state.minutes_left = get_minutes_left()
        st.session_state.minutes_checked = True
    if st.session_state.minutes_left is None:
        st.write("Free avatar minutes left this month: unknown")
    else:
        st.write(f"Free avatar minutes left this month: {st.session_state.minutes_left}")
        if st.session_state.minutes_left < 2:
            st.warning("The free avatar minutes for this month are used up. You can still practise in Text mode.")
    ensure_priya_prompt("welcome", "Hi! I'm Priya. What's your name?")
    show_chat()
    value = st.chat_input("Type your name and press Enter")
    if value is not None:
        if not value.strip():
            st.error("Please type your name so I know what to call you.")
        else:
            st.session_state.name = clean_one_line(value, 40)
            st.session_state.chat.append({"who": "user", "text": st.session_state.name})
            st.session_state.step = "role"
            st.rerun()


# Render the role question and capture its answer.
def show_role_screen():
    st.title("AI Interviewer")
    st.write("Practise a real interview with an AI video interviewer. It takes about 5 minutes.")
    prompt = f"Nice to meet you, {st.session_state.name}! Which role are you applying for?"
    ensure_priya_prompt("role", prompt)
    show_chat()
    st.caption("For example: AI Engineer, Software Developer.")
    value = st.chat_input("Type the role, for example AI Engineer")
    if value is not None:
        if not value.strip():
            st.error("Please type the role you are applying for.")
        else:
            st.session_state.role = clean_one_line(value, 60)
            st.session_state.chat.append({"who": "user", "text": st.session_state.role})
            st.session_state.step = "resume"
            st.rerun()


# Upload and validate the PDF, then create interview questions.
def show_resume_screen():
    st.title("AI Interviewer")
    ensure_priya_prompt("resume", "Great. Please upload your resume as a PDF.")
    show_chat()
    uploaded = st.file_uploader(
        "Upload your resume (PDF only, up to 5 MB)",
        type=["pdf"],
        key="resume_upload",
    )
    continue_clicked = st.button("Continue", disabled=uploaded is None)
    st.caption("Your resume text is sent to an AI service to write your questions. This app does not store it anywhere.")
    if st.session_state.get("question_error"):
        st.error(st.session_state.question_error)
        if st.button("Try again"):
            st.session_state.question_error = False
            try:
                with st.spinner("Writing your interview questions..."):
                    st.session_state.questions = make_questions(
                        st.session_state.role, st.session_state.resume_text
                    )
                st.session_state.chat.append({
                    "who": "assistant",
                    "text": f"Your 3 questions are ready, {st.session_state.name}.",
                })
                st.session_state.step = "choose"
                st.rerun()
            except Exception as error:
                st.session_state.question_error = str(error)
                st.rerun()

    if continue_clicked:
        try:
            with st.spinner("Reading your resume..."):
                st.session_state.resume_text = read_resume(uploaded)
        except Exception as error:
            st.error(str(error))
            return
        try:
            with st.spinner("Writing your interview questions..."):
                st.session_state.questions = make_questions(
                    st.session_state.role, st.session_state.resume_text
                )
        except Exception as error:
            st.session_state.question_error = str(error)
            st.rerun()
        st.session_state.chat.append({
            "who": "assistant",
            "text": f"Your 3 questions are ready, {st.session_state.name}.",
        })
        st.session_state.step = "choose"
        st.rerun()


# Let the candidate choose video or text mode.
def show_choose_screen():
    st.title("AI Interviewer")
    ensure_priya_prompt("choose", "How would you like to take the interview?")
    show_chat()
    left, right = st.columns(2)
    video_disabled = isinstance(st.session_state.minutes_left, int) and st.session_state.minutes_left < 2
    with left:
        video_clicked = st.button(
            "Start video interview",
            type="primary",
            disabled=video_disabled,
            use_container_width=True,
        )
        st.caption("Uses up to 2 free avatar minutes. Allow your microphone when the browser asks.")
        if video_disabled:
            st.warning("The free avatar minutes for this month are used up. You can still practise in Text mode.")
    with right:
        text_clicked = st.button("Use text mode", use_container_width=True)
        st.caption("Same 3 questions, but you type your answers.")

    if text_clicked:
        st.session_state.mode = "text"
        st.session_state.step = "text"
        st.rerun()
    if video_clicked:
        try:
            with st.spinner("Getting your video interviewer ready..."):
                st.session_state.agent_id = create_interviewer(
                    st.session_state.name,
                    st.session_state.role,
                    st.session_state.questions,
                )
        except Exception as error:
            message = str(error)
            if "Beyond Presence key" in message or "required API key" in message:
                st.error(message)
            elif "free avatar minutes" in message:
                st.warning(message)
                st.session_state.minutes_left = 0
            else:
                st.error(message)
            return
        st.session_state.mode = "video"
        st.session_state.step = "video"
        st.rerun()


# Embed the Beyond Presence interviewer page.
def show_video_screen():
    st.header(f"Your interview, {st.session_state.name}")
    st.write(
        "Allow your microphone when your browser asks. The interviewer will greet you and ask 3 short questions, "
        "one at a time. Speak your answer, then wait for the next question. The interview lasts about 90 seconds "
        "and ends by itself after at most 2 minutes."
    )
    agent_id = st.session_state.agent_id
    components.html(
        f'<iframe src="https://bey.chat/{agent_id}" '
        'allow="camera; microphone; fullscreen" allowfullscreen '
        'style="width:100%; height:600px; border:none; border-radius:12px;"></iframe>',
        height=620,
    )
    st.link_button(
        "Video not showing? Open it in a new tab",
        f"https://bey.chat/{agent_id}",
    )
    if st.button("I finished the interview", type="primary", use_container_width=True):
        st.session_state.step = "scoring"
        st.rerun()


# Present the three questions as text fields.
def show_text_screen():
    st.header(f"Text interview for {st.session_state.role}")
    st.write("Answer each question in a few sentences.")
    answers = []
    for index, question in enumerate(st.session_state.questions):
        st.markdown(f"**Question {index + 1} of 3: {question}**")
        answer = st.text_area(
            f"Answer {index + 1}",
            height=150,
            label_visibility="hidden",
            placeholder="Type your answer here",
            key=f"text_answer_{index}",
        )
        answers.append(answer)
    if st.button("Submit my answers", type="primary"):
        if not any(answer.strip() for answer in answers):
            st.error("Please answer at least one question before submitting.")
            return
        st.session_state.answers = [answer.strip() for answer in answers]
        st.session_state.step = "scoring"
        st.rerun()


# Collect a video transcript and score both interview modes.
def show_scoring_screen():
    if st.session_state.mode == "video":
        try:
            with st.spinner("Collecting what was said in your interview..."):
                if not st.session_state.get("conversation_text"):
                    st.session_state.conversation_text = get_conversation_text(
                        st.session_state.agent_id
                    )
        except Exception as error:
            message = str(error)
            if "key was not accepted" in message:
                st.error(message)
            elif "didn't hear any answers" in message:
                st.error(message)
                col1, col2 = st.columns(2)
                if col1.button("Try the video interview again"):
                    st.session_state.step = "choose"
                    st.session_state.conversation_text = None
                    st.rerun()
                if col2.button("Use text mode"):
                    st.session_state.mode = "text"
                    st.session_state.step = "text"
                    st.rerun()
            else:
                st.error(message)
                col1, col2 = st.columns(2)
                if col1.button("Try again"):
                    st.session_state.conversation_text = None
                    st.rerun()
                if col2.button("Use text mode"):
                    st.session_state.mode = "text"
                    st.session_state.step = "text"
                    st.rerun()
            return

    conversation = st.session_state.conversation_text
    if st.session_state.mode == "text":
        conversation = "\n".join(
            f"Question {index + 1}: {question}\nAnswer {index + 1}: {answer}"
            for index, (question, answer) in enumerate(
                zip(st.session_state.questions, st.session_state.answers)
            )
        )
    try:
        with st.spinner("Scoring your answers..."):
            st.session_state.result = score_interview(
                st.session_state.role,
                st.session_state.resume_text,
                st.session_state.questions,
                conversation,
            )
    except Exception as error:
        message = str(error)
        if "required API key" in message:
            st.error(message)
        else:
            st.error("The AI could not score your interview right now. Your answers are kept for this session. Please wait a moment and click Try again.")
        if st.button("Try again"):
            st.session_state.result = None
            st.rerun()
        return
    st.session_state.step = "scorecard"
    st.rerun()


# Display the final interview scorecard.
def show_scorecard_screen():
    result = st.session_state.result
    st.title("Your interview scorecard")
    st.caption(f"{st.session_state.name} · {st.session_state.role}")
    left, right = st.columns(2)
    left.metric("Interview score", f"{result['interview_score']} / 100")
    right.metric("Resume fit for this role", f"{result['resume_fit_percent']}%")

    st.subheader("How you did, question by question")
    for index, answer in enumerate(result["answers"]):
        question = st.session_state.questions[index]
        with st.expander(f"Q{index + 1}: {question}  ·  {answer['score']}/10"):
            st.write("What you said:")
            st.write(answer["summary"])
            st.write("What was missing:")
            if answer["missing"]:
                for point in answer["missing"]:
                    st.write(f"- {point}")
            else:
                st.write("Nothing important was missing")

    st.subheader("Skills missing from your resume")
    for skill in result["missing_skills"]:
        st.write(f"- {skill}")

    st.subheader("One project to add to your resume")
    st.info(result["project_idea"])
    if st.button("Start a new interview", type="primary"):
        reset_session()


# Route one session at a time to the appropriate screen.
def main():
    init_session()
    if st.query_params.get("start") == "1":
        st.session_state.step = "name"
        del st.query_params["start"]
    try:
        if st.session_state.step != "landing":
            apply_app_styles()
            show_topbar()
        screens = {
            "landing": render_landing,
            "name": show_name_screen,
            "role": show_role_screen,
            "resume": show_resume_screen,
            "choose": show_choose_screen,
            "video": show_video_screen,
            "text": show_text_screen,
            "scoring": show_scoring_screen,
            "scorecard": show_scorecard_screen,
        }
        screens.get(st.session_state.step, show_name_screen)()
    except Exception:
        st.error("Something went wrong. Please click Start over and try again.")
        if st.button("Start over"):
            reset_session()


if __name__ == "__main__":
    main()
