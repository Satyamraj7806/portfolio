from flask import Flask, render_template

app = Flask(__name__)

# --- YOUR PERSONAL DATA (UPDATED) ---
# This dictionary contains all the information that will be displayed on the page.
portfolio_data = {
    "name": "Satyam Raj",
    "headline": "Backend Developer & Aspiring Cybersecurity Professional",
    "introduction": "My experience in backend development taught me how to build applications. I'm now focusing on cybersecurity to learn how to break them, so I can better defend them.",
    "contact": {
        "email": "Satyamraj78@proton.me",
        "linkedin": "https://www.linkedin.com/in/satyam-raj-b07813317",
        "github": "https://github.com/Satyamraj7806",
        "tryhackme": "https://tryhackme.com/p/0786satyamraj",
        "linktree": "https://linktr.ee/Satyamraj78"
    },
    "projects": [
        {
            "title": "NoteBox - Secure Note-Taking API",
            "description": "A backend API for a note-taking application, allowing users to securely create, retrieve, update, and delete their notes.",
            "relevance": "Leveraged FastAPI's automatic data validation with Pydantic models to ensure data integrity and prevent common injection attacks at the API endpoint level.",
            "tech": ["Python", "FastAPI", "MongoDB", "Bootstrap"],
            "link": "https://github.com/Satyamraj7806/Notebox"
        },
        {
            "title": "Python Virtual Assistant",
            "description": "A command-line virtual assistant built in Python that can perform tasks like opening applications, fetching information, and executing system commands.",
            "relevance": "This project showcases strong Python scripting skills, a core competency for automating security tasks, developing custom tools, and creating proof-of-concept exploits.",
            "tech": ["Python", "SpeechRecognition", "pyttsx3"],
            "link": "https://github.com/Satyamraj7806/BLACK-WIDOW-VIRTUAL-ASSISTANT"
        },
        {
            "title": "The Trade Hub - E-commerce Marketplace",
            "description": "A full-stack e-commerce marketplace application built with Python and Flask, allowing users to browse and list products.",
            "relevance": "Implemented user session management and input validation within the Flask framework to protect against common web vulnerabilities like Cross-Site Scripting (XSS).",
            "tech": ["Python", "Flask", "Bootstrap", "HTML", "CSS"],
            "link": "https://github.com/Satyamraj7806/THE-TRADE-HUB"
        }
    ],
    "skills": {
        "Languages": ["C", "C++", "Python", "HTML5", "CSS3", "JavaScript"],
        "Frameworks/Libraries": ["Flask", "Jinja", "FastAPI"],
        "Databases": ["SQLite", "MongoDB", "SQLAlchemy"],
        "Other Tools/Concepts": ["Apache", "Adobe", "Figma", "Canva"]
    }
}

@app.route("/")
def home():
    return render_template("index.html", data=portfolio_data)

# This is the critical part - make sure it is exactly like this
if __name__ == "__main__":
    app.run(debug=True)