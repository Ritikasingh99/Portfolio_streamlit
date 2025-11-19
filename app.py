import streamlit as st
from streamlit.components.v1 import html
import os, base64

# Page config
st.set_page_config(page_title="Ritika Singh | Portfolio", layout="wide")

# Custom CSS for navbar
st.markdown("""
    <style>
        /* Page base */
       

       html, body, [class*="css"], .stApp, .main, .block-container, .streamlit-expanderHeader {
            background: #000000 !important;
            color: #ffffff !important;
            font-family: 'Poppins', sans-serif;
            z-index: 1;
        }

        .navbar {
            position: sticky;
            display: flex; justify-content: space-between; align-items: center;
            position: sticky;
            padding: 0.35rem 0.8rem;
            min-height: 44px;
            /* changed to dark blue to black gradient */
            background: linear-gradient(90deg,
                rgba(0, 32, 91, 0.98) 0%,
                rgba(0, 16, 45, 0.9) 50%,
                rgba(0, 0, 0, 1) 100%);
            color: white;
            border-radius: 8px;
            margin-bottom: 1rem;
            box-shadow: 0 4px 12px rgba(0, 32, 91, 0.08);
            position: relative;
            z-index: 5;
        }

        .navbar h1 {
            font-size: 3rem;
            margin: 0;
            line-height: 1;
            color: #ffffff;
            /* gentle pinkish glow on the title */
            text-shadow: 0 0 8px rgba(255,77,178,0.03);
        }

        /* keep the P purple as before */
        h1::first-letter { color: #800080; }

        .nav-buttons a {
            color: white;
            text-decoration: none;
            margin-left: 10px;
            font-weight: 500;
            font-size: 0.9rem;
            padding: 6px 8px;
            display: inline-block;
            transition: color 0.18s ease, transform 0.18s ease, box-shadow 0.18s ease;
            transform-origin: center;
        }

        .nav-buttons a:hover {
            color: #800080;                           /* purple on hover (kept) */
            transform: scale(1.08);
            box-shadow: 0 6px 18px rgba(139,0,87,0.06); /* subtle pink glow on hover */
        }

        /* active / focus accent uses dark-pink */
        .nav-buttons a:focus,
        .nav-buttons a:active {
            outline: none;
            color: #ff4db2;
            box-shadow: 0 6px 20px rgba(255,77,178,0.09);
        }

        /* small, subtle pink accents for section rules */
        hr {
            border: 0;
            height: 1px;
            background: linear-gradient(90deg, rgba(255,77,178,0.02), rgba(255,77,178,0.05), rgba(0,0,0,0));
        }
        
        .custom-button {
            display: inline-block;
            padding: 8px 20px;
            margin: 10px 10px 10px 0;
            border-radius: 25px;
            background: linear-gradient(90deg, #800080, #0066ff);
            color: white;
            text-decoration: none;
            font-size: 0.9rem;
            font-weight: 500;
            border: none;
            transition: all 0.3s ease;
        }
        
        .custom-button:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.3);
        }

        /* Style for all section headings */
        h2 {
            font-size: 2rem;
            margin: 010px 20px;
            font-weight: 600;
            padding: 10px 10px 10px 10px ;
            border-radius: 8px;
            color: #ffffff;
            background: linear-gradient(90deg, #800080 0%, #1e90ff 100%); /* purple -> blue */
            box-shadow: 0 6px 18px rgba(30,144,255,0.08);
        }

        /* Except the typewriter-first heading: remove the background so it stays as before */
        .typewriter-container h2 {
            background: transparent !important;
            color: inherit !important;
            padding: 0 !important;
            border-radius: 0 !important;
            box-shadow: none !important;
            display: block !important;
        }

        .typewriter-container {
            font-family: 'Courier New', Courier, monospace;
            margin-bottom: 2rem;
            
        }

        .typewriter-name {
            overflow: hidden;
            white-space: nowrap;
            margin: 0;
            animation: 
                type-and-hide 15s cubic-bezier(0.645, 0.045, 0.355, 1) infinite;
        }

        .typewriter-bio {
            overflow: hidden;
            white-space: pre-wrap;
            margin: 0;
            opacity: 0;
            animation: 
                type-and-hide-bio 15s cubic-bezier(0.645, 0.045, 0.355, 1) infinite;
            animation-delay: 2.5s;
        }

        .typewriter-bio span {
            background: linear-gradient(90deg, #ff69b4, #1e90ff);
            -webkit-background-clip: text;
            background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 500;
        }

        @keyframes type-and-hide {
            0%, 100% {
                width: 0;
                opacity: 0;
            }
            10%, 80% {
                width: 100%;
                opacity: 1;
            }
            90% {
                width: 0;
                opacity: 0;
            }
        }

        @keyframes type-and-hide-bio {
            0%, 100% {
                width: 0;
                opacity: 0;
            }
            20%, 70% {
                width: 100%;
                opacity: 1;
                background: linear-gradient(90deg, #ff69b4, #1e90ff);
                -webkit-background-clip: text;
                background-clip: text;
            }
            80% {
                width: 0;
                opacity: 0;
            }
        }

        /* Skills grid */
        .skills-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
            gap: 50px;
            align-items: center;
            margin-top: 50px;
        }
        .skill {
            display:flex;
            flex-direction:column;
            align-items:center;
            justify-content:center;
            background: rgba(255,255,255,0.02);
            padding: 12px;
            border-radius: 10px;
            min-height: 150px;
            box-shadow: 0 4px 10px rgba(0,0,0,0.35);
            transition: transform .18s ease, box-shadow .18s ease;
        }
        .skill:hover {
            transform: translateY(-6px);
            box-shadow: 0 10px 24px rgba(0,0,0,0.5);
        }
        .skill i {
            color: #1e90ff;
            margin-bottom: 8px;
        }
        .skill img {
            width: 200px;
            height: 200px;
            object-fit: contain;
            margin-bottom: 8px;
            filter: drop-shadow(0 4px 8px rgba(0,0,0,0.45));
            border-radius: 20 px; /* rounded corners */
        }
        .skill .label {
            color: #ffffff;
            font-size: 0.95rem;
            text-align:center;
            margin-top:12px;
        }

        /* Education styling: larger text and highlighted institution names */
        .education-section {
            font-size: 1.5rem;                 /* increased font size for the education section */
            color: #ffffff;
            line-height: 1.6;
            margin-top: 0.5rem;
        }
        .education-section .edu-item {
            margin: 6px 0;
        }
        .education-section .edu-name {
            color: #0d4b99;                     /* dark blue highlight color */
            font-weight: 700;
            background: rgba(13,75,153,0.06);  /* subtle blue background highlight */
            padding: 2px 8px;
            border-radius: 6px;
        }
        
        /* Certificate section styling */
        .cert-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr)); /* increased from 250px */
            gap: 50px;
            padding: 20px;
        }

        .cert-item {
            background: rgba(255, 255, 255, 0.05);
            border-radius: 12px;
            padding: 50px;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            max-width: 1200px; /* increased from 1000px */
            margin: 0 auto;
        }

        .cert-item:hover {
            transform: translateY(-5px);
            box-shadow: 0 10px 20px rgba(0, 0, 0, 0.2);
        }

        .cert-img {
            width: 100%;
            height: auto;
            max-height: 600px; /* increased from 500px */
            object-fit: contain;
            border-radius: 8px;
            margin-bottom: 20px;
        }

        .cert-title {
            color: white;
            font-size: 1.1rem; /* increased from 0.9rem */
            margin-top: 12px;
            text-align: center;
            padding: 0 10px;
        }
    </style>
""", unsafe_allow_html=True)

# Navbar
st.markdown("""
<div class="navbar">
  <h1>Portfolio</h1>
  <div class="nav-buttons">
    <a href="#skills">Skills</a>
    <a href="#education">Education</a>
    <a href="#projects">Projects</a>
    <a href="#experience">Experience</a>
    <a href="#certificates">Certificates</a>
    <a href="#contact">Contact</a>
  </div>
</div>
""", unsafe_allow_html=True)

# Main layout
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("""
        <div class="typewriter-container">
            <div class="typewriter-name">
                <h2>Hi, I'm <span style='color:#1e90ff;font-size:3rem'>Ritika Singh</span></h2>
            </div>
            <div class="typewriter-bio">
                <span style='font-size:1.3rem'>
                    A passionate Computer Science Engineer who loves building intelligent systems and creating impactful projects using AI, ML, and modern web technologies.
                </span>
            </div>
        </div>
    """, unsafe_allow_html=True )
    
    # Add the buttons
    st.markdown("""
        <a href="your_resume_link_here" target="_blank" class="custom-button">Resume</a>
        <a href="https://github.com/Ritikasingh99" target="_blank" class="custom-button">GitHub</a>
    """, unsafe_allow_html=True)

with col2:
    # Display the provided humanoid robot face image instead of the 3D model
    robot_path = os.path.join(os.path.dirname(__file__), "robot_face.png")
    if os.path.exists(robot_path):
        with open(robot_path, "rb") as f:
            robot_src = "data:image/png;base64," + base64.b64encode(f.read()).decode()
    else:
        # fallback: if you haven't saved the image locally yet, put the file name or a URL here
        robot_src = "robot_face.png"

    st.markdown(f"""
    <div style="width:100%;height:480px;display:flex;justify-content:center;align-items:center;">
      <img src="{robot_src}" alt="Humanoid Robot Face" style="width:500px;height:500px;object-fit:contain;border-radius:50px;box-shadow:1000px 100px 100px black;" />
    </div>
    """, unsafe_allow_html=True)

# load local python.png into a data URI so the <img> works inside unsafe HTML
python_img_path = os.path.join(os.path.dirname(__file__), "python.png")
if os.path.exists(python_img_path):
    with open(python_img_path, "rb") as f:
        python_img_src = "data:image/png;base64," + base64.b64encode(f.read()).decode()
else:
    # fallback to a hosted python icon if local file not found
    python_img_src = "python.png"
   
   #CPP icon 
cpp_img_path = os.path.join(os.path.dirname(__file__), "cpp.png")
if os.path.exists(cpp_img_path):
    with open(cpp_img_path, "rb") as f:
        cpp_img_src = "data:image/png;base64," + base64.b64encode(f.read()).decode()
else:
    # fallback to a hosted cpp icon if local file not found
    cpp_img_src = "cpp.png"
    
#JS icon
js_img_path = os.path.join(os.path.dirname(__file__), "js.png")
if os.path.exists(js_img_path):
    with open(js_img_path, "rb") as f:
        js_img_src = "data:image/png;base64," + base64.b64encode(f.read()).decode()
else:
    # fallback to a hosted js icon if local file not found
    js_img_src = "js.png"


#html icon
html_img_path = os.path.join(os.path.dirname(__file__), "html.png")
if os.path.exists(html_img_path):
    with open(html_img_path, "rb") as f:
        html_img_src = "data:image/png;base64," + base64.b64encode(f.read()).decode()
else:
    # fallback to a hosted html icon if local file not found
    html_img_src = "html.png"

#css icon

css_img_path = os.path.join(os.path.dirname(__file__), "css.png")
if os.path.exists(css_img_path):
    with open(css_img_path, "rb") as f:
        css_img_src = "data:image/png;base64," + base64.b64encode(f.read()).decode()
else:
    # fallback to a hosted css icon if local file not found
    css_img_src = "css.png"
    

# react icon
react_img_path = os.path.join(os.path.dirname(__file__), "react.png")
if os.path.exists(react_img_path):
    with open(react_img_path, "rb") as f:
        react_img_src = "data:image/png;base64," + base64.b64encode(f.read()).decode()
else:
    # fallback to a hosted react icon if local file not found
    react_img_src = "react.png"
    
#streamlit icon
streamlit_img_path = os.path.join(os.path.dirname(__file__), "streamlit.png")
if os.path.exists(streamlit_img_path):
    with open(streamlit_img_path, "rb") as f:
        streamlit_img_src = "data:image/png;base64," + base64.b64encode(f.read()).decode()
else:
    # fallback to a hosted streamlit icon if local file not found
    streamlit_img_src = "streamlit.png"


#ml icon
ml_img_path = os.path.join(os.path.dirname(__file__), "ml.png")
if os.path.exists(ml_img_path):
    with open(ml_img_path, "rb") as f:
        ml_img_src = "data:image/png;base64," + base64.b64encode(f.read()).decode()
else:
    # fallback to a hosted ml icon if local file not found
    ml_img_src = "ml.png"

# pb icon
pb_img_path = os.path.join(os.path.dirname(__file__), "pb.png")
if os.path.exists(pb_img_path):
    with open(pb_img_path, "rb") as f:
        pb_img_src = "data:image/png;base64," + base64.b64encode(f.read()).decode()
else:
    # fallback to a hosted pb icon if local file not found
    pb_img_src = "pb.png"


# dsa icon
dsa_img_path = os.path.join(os.path.dirname(__file__), "dsa.png")
if os.path.exists(dsa_img_path):
    with open(dsa_img_path, "rb") as f:
        dsa_img_src = "data:image/png;base64," + base64.b64encode(f.read()).decode()
else:
    # fallback to a hosted dsa icon if local file not found
    dsa_img_src = "dsa.png"

# Sections
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("<h2 id='skills'> Skills</h2>", unsafe_allow_html=True)
st.markdown(f"""
<div class="skills-grid">
  <div class="skill"><img src="{python_img_src}" alt="Python" class="skill-img"><div class="label">Python</div></div>
  <div class="skill"><img src="{cpp_img_src}" alt="C++" class="skill-img"><div class="label">C++</div></div>
  <div class="skill"><img src="{js_img_src}" alt="JavaScript" class="skill-img"><div class="label">JavaScript</div></div>
  <div class="skill"><img src="{html_img_src}" alt="HTML" class="skill-img"><div class="label">HTML</div></div>
  <div class="skill"><img src="{css_img_src}" alt="CSS" class="skill-img"><div class="label">CSS</div></div>
  <div class="skill"><img src="{react_img_src}" alt="React" class="skill-img"><div class="label">React</div></div>
  <div class="skill"><img src="{streamlit_img_src}" alt="Streamlit" class="skill-img"><div class="label">Streamlit</div></div>
  <div class="skill"><img src="{ml_img_src}" alt="Machine Learning" class="skill-img"><div class="label">Machine Learning</div></div>
  <div class="skill"><img src="{pb_img_src}" alt="Problem Solving" class="skill-img"><div class="label">Problem Solving</div></div>
  <div class="skill"><img src="{dsa_img_src}" alt="DSA" class="skill-img"><div class="label">DSA</div></div>
</div>
""", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True) 

st.markdown("<h2 id='education'> Education</h2>", unsafe_allow_html=True)

# replace simple st.write lines with styled HTML for education (bullet list)
st.markdown("""
<div class="education-section">
  <ul>
    <li class="edu-item">B.Tech in Computer Science Engineering – <span class="edu-name">University Of Kalyani</span> (2022-2026)</li>
    <li class="edu-item">XII (Science) – <span class="edu-name">Creative School Of Learning</span> (2021-2022)</li>
    <li class="edu-item">X – <span class="edu-name">G.B Memorial Institution</span> (2019-2020)</li>
  </ul>
</div>
""", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True) 

st.markdown("<h2 id='projects'> Projects</h2>", unsafe_allow_html=True)
#project 1
st.markdown("<h3>Resume Analyzer</h3>", unsafe_allow_html=True)
st.write("- Built a system that analyzes resumes and extracts key skills, experience, and relevant keywords using NLP.")
st.write("- Implemented automated scoring to match resumes with job descriptions for better candidate–role alignment.")
st.write("- Designed a simple, user-friendly interface to upload resumes and instantly view structured insights and recommendations.")
  # Add the buttons
st.markdown("""
    <a href="your_resume_link_here" target="_blank" class="custom-button">Live Demo</a>
    <a href="https://github.com/Ritikasingh99/resume_analyzer" target="_blank" class="custom-button">GitHub Link</a>
""", unsafe_allow_html=True)

#project 2
st.markdown("<h3>Fake News Detection</h3>", unsafe_allow_html=True)
st.write("- Developed an NLP-based model to classify news articles as real or fake using text processing and machine learning techniques.")
st.write("- Implemented preprocessing steps like tokenization, stop-word removal, and vectorization for accurate prediction.")
st.write("- Built a streamlined interface to input news text and receive instant credibility analysis with model confidence.")
  # Add the buttons
st.markdown("""
    <a href="your_resume_link_here" target="_blank" class="custom-button">Live Demo</a>
    <a href="https://github.com/Ritikasingh99/Fake_news_detector" target="_blank" class="custom-button">GitHub Link</a>
""", unsafe_allow_html=True)

#project 3
st.markdown("<h3>Face Expression detection</h3>", unsafe_allow_html=True)
st.write("- Developed a real-time face expression detection system using JavaScript with live camera input.")
st.write("- Integrated a facial emotion recognition API to accurately classify expressions like happy, sad, angry, and neutral.")
st.write("- Implemented smooth, browser-based live detection without installations, providing instant and interactive results.")
  # Add the buttons
st.markdown("""
    <a href="your_resume_link_here" target="_blank" class="custom-button">Live Demo</a>
    <a href="https://github.com/Ritikasingh99/face_expression_detection" target="_blank" class="custom-button">GitHub Link</a>
""", unsafe_allow_html=True)




#project 4
st.markdown("<h3>Twitter Sentiment Analysis</h3>", unsafe_allow_html=True)
st.write("- This is a web-based sentiment analysis tool that fetches Twitter data and predicts whether tweets are positive, negative, or neutral.")
st.write("- It provides insights into public opinion by analyzing the emotional tone of tweet content.")

  # Add the buttons
st.markdown("""
    <a href="https://sentiment-analysis-on-twitter-data-rybplovrk7rwnr8mhtymqd.streamlit.app/" target="_blank" class="custom-button">Live Demo</a>
    <a href="https://github.com/Ritikasingh99/Sentiment-Analysis-on-Twitter-Data" target="_blank" class="custom-button">GitHub Link</a>
""", unsafe_allow_html=True)

#project 5
st.markdown("<h3>Speech to Text App</h3>", unsafe_allow_html=True)
st.write("- This project is a Python-based Speech-to-Text application that converts spoken audio into accurate, real-time text.")
st.write("- It uses speech recognition libraries to capture voice input through a microphone and process it into readable text.")
st.write("- The app provides a simple and user-friendly interface for quick and efficient voice-to-text conversion.")
  # Add the buttons
st.markdown("""
    <a href="your_resume_link_here" target="_blank" class="custom-button">Live Demo</a>
    <a href="https://github.com/Ritikasingh99/speech-to-text-app" target="_blank" class="custom-button">GitHub Link</a>
""", unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True) 


st.markdown("<h2 id='experience'> Experience</h2>", unsafe_allow_html=True)
st.markdown("<h3>Artificial Intelligence Internship in Codec Technologies - September 2025 - October 2025</h3>", unsafe_allow_html=True)

st.write("- Built an interactive chatbot using Natural Language Processing (NLP) techniques to handle real-time user queries efficiently.")
st.write("- Implemented a Sentiment Analysis model leveraging Machine Learning algorithms to classify user opinions from text data with high accuracy.")
st.write("-  Utilized Python, Scikit-learn, and NLP libraries (NLTK, SpaCy) for data preprocessing, model training, and evaluation.")

st.markdown("<hr>", unsafe_allow_html=True) 

st.markdown("<h2 id='certificates'> Certificates</h2>", unsafe_allow_html=True)

# Load all certificate images
cert_paths = {
    'accenture': 'cert1.png',
    'tata': 'cert2.png',
    'ea': 'cert3.png',
    'hackerrank': 'cert4.png',
    'deloitte': 'cert5.png'
}

cert_sources = {}
for key, filename in cert_paths.items():
    path = os.path.join(os.path.dirname(__file__), filename)
    if os.path.exists(path):
        with open(path, "rb") as f:
            cert_sources[key] = "data:image/png;base64," + base64.b64encode(f.read()).decode()
    else:
        cert_sources[key] = filename

# Replace the existing certificates section with:
st.markdown(f"""
<div class="cert-grid">
    <div class="cert-item">
        <img src="{cert_sources['accenture']}" alt="Accenture Certificate" class="cert-img">
        <div class="cert-title">Developer and Technology Job Simulation - Accenture</div>
    </div>
    <div class="cert-item">
        <img src="{cert_sources['tata']}" alt="Tata Certificate" class="cert-img">
        <div class="cert-title">GenAI Powered Data Analytics Job Simulation - TATA</div>
    </div>
    <div class="cert-item">
        <img src="{cert_sources['ea']}" alt="EA Certificate" class="cert-img">
        <div class="cert-title">Software Engineering Job Simulation - Electronic Arts</div>
    </div>
    <div class="cert-item">
        <img src="{cert_sources['hackerrank']}" alt="HackerRank Certificate" class="cert-img">
        <div class="cert-title">CSS (Basic) - HackerRank</div>
    </div>
    <div class="cert-item">
        <img src="{cert_sources['deloitte']}" alt="Deloitte Certificate" class="cert-img">
        <div class="cert-title">Cyber Job Simulation - Deloitte</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<h2 id='contact'> Contact</h2>", unsafe_allow_html=True)

st.markdown("""
<div class="education-section">
  <ul>
    <li class="edu-item"><span class="edu-name">Phone NO.</span> (+91 6289822519)</li>
    <li class="edu-item"><span class="edu-name">Email ID</span>ritikasingh50485@gmail.com</li>
    <li class="edu-item"> <span class="edu-name">LinkedIn</span> Ritika Singh(www.linkedin.com/in/ritika-singh2029)</li>
    
  </ul>
</div>
""", unsafe_allow_html=True)