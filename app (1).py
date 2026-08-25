import os
import gradio as gr
from google import genai

API_KEY = os.environ.get("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.6-flash"

def ask_ai(prompt):
    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )
    return response.text

def tutor(question):
    return ask_ai(
        f"Explain this student's question simply and clearly:\n{question}"
    )

def quiz(topic):
    return ask_ai(
        f"Create 5 MCQs about {topic}. Give A, B, C, D options and correct answers."
    )

def study_plan(subjects, exam_date, hours):
    return ask_ai(
        f"Create a realistic study plan.\nSubjects: {subjects}\n"
        f"Exam date: {exam_date}\nHours per day: {hours}"
    )

def career(marks, subjects, interests, skills):
    return ask_ai(
        f"Suggest suitable career options for a student.\n"
        f"Marks: {marks}\nSubjects: {subjects}\n"
        f"Interests: {interests}\nSkills: {skills}"
    )

def student_profile(name, student_class, marks, subjects, interests, skills):
    return ask_ai(
        f"Create a personalized student development report.\n"
        f"Name: {name}\nClass: {student_class}\nMarks: {marks}\n"
        f"Subjects: {subjects}\nInterests: {interests}\nSkills: {skills}"
    )

def learning_challenge(topic):
    return ask_ai(
        f"""Create a complete learning experience about {topic}.

Include:
1. AI Explanation
2. 3 MCQs with answers
3. Smart Study Tip
4. Career Connection
5. Beginner Mini Project Idea
"""
    )

with gr.Blocks(title="EDUVISION AI") as app:

    gr.Markdown("""
    # 🎓 EDUVISION AI
    ### Your AI-Powered Future Starts Here 🚀

    **Learn • Practice • Plan • Discover • Grow**
    """)

    with gr.Tabs():

        with gr.Tab("🏠 Home"):
            gr.Markdown("""
            ## 👋 Welcome to EDUVISION AI

            An AI-powered education platform that helps students
            learn, practice, plan studies and explore careers.

            🤖 AI Tutor  
            📝 Quiz Generator  
            📚 Study Planner  
            🎯 Career Advisor  
            ⭐ Student Profile  
            🌟 Smart Learning Challenge
            """)

        with gr.Tab("🤖 AI Tutor"):
            q = gr.Textbox(label="Ask your question", lines=3)
            qb = gr.Button("✨ Ask AI Tutor")
            qo = gr.Markdown()
            qb.click(tutor, q, qo)

        with gr.Tab("📝 Quiz Generator"):
            qt = gr.Textbox(label="Enter Topic")
            qgb = gr.Button("✨ Generate Quiz")
            qgo = gr.Markdown()
            qgb.click(quiz, qt, qgo)

        with gr.Tab("📚 Study Planner"):
            subjects = gr.Textbox(label="Subjects")
            exam = gr.Textbox(label="Exam Date")
            hours = gr.Textbox(label="Study Hours Per Day")
            spb = gr.Button("✨ Create Study Plan")
            spo = gr.Markdown()
            spb.click(study_plan, [subjects, exam, hours], spo)

        with gr.Tab("🎯 Career Advisor"):
            marks = gr.Textbox(label="Marks")
            cs = gr.Textbox(label="Favorite Subjects")
            interests = gr.Textbox(label="Interests")
            skills = gr.Textbox(label="Skills")
            cb = gr.Button("✨ Find My Career")
            co = gr.Markdown()
            cb.click(career, [marks, cs, interests, skills], co)

        with gr.Tab("⭐ Student Profile"):
            name = gr.Textbox(label="Name")
            cls = gr.Textbox(label="Class")
            pm = gr.Textbox(label="Marks")
            ps = gr.Textbox(label="Favorite Subjects")
            pi = gr.Textbox(label="Interests")
            pskills = gr.Textbox(label="Skills")
            pb = gr.Button("✨ Create My AI Profile")
            po = gr.Markdown()
            pb.click(
                student_profile,
                [name, cls, pm, ps, pi, pskills],
                po
            )

        with gr.Tab("🌟 Learning Challenge"):
            topic = gr.Textbox(
                label="Enter Any Topic",
                placeholder="Example: Artificial Intelligence",
                lines=2
            )
            lb = gr.Button("🚀 Start My Learning Challenge")
            lo = gr.Markdown()
            lb.click(learning_challenge, topic, lo)

    gr.Markdown("""
    ---
    ### 🎓 EDUVISION AI
    **Smart Learning • Smarter Future 🚀**
    """)

app.launch(server_name="0.0.0.0", server_port=int(os.environ.get("PORT", 7860)))
