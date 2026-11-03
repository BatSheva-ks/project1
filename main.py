import os
import time
from google import genai
from dotenv import load_dotenv
import gradio as gr

# טעינת המפתח מקובץ ה-.env
load_dotenv()

# אתחול הלקוח של גוגל
client = genai.Client()

system_prompt = """
אתה עוזר שורת פקודה (טרמינל) מומחה ל-Windows PowerShell.
המשימה שלך היא לתרגם בקשות בשפה טבעית לפקודות טרמינל הניתנות להרצה.

חוקים קריטיים:
1. החזר אך ורק את פקודת הטרמינל המדויקת.
2. אל תספק שום הסברים, הקשר או טקסט שיחתי.
3. אל תעטוף את הפקודה בסימוני Markdown של קוד (ללא ```).
"""

def translate_to_cli(user_request):
    if not user_request.strip():
        return "נא להכניס בקשה כלשהי."
    
    max_retries = 3
    for attempt in range(max_retries):
        try:
            response = client.models.generate_content(
                model='gemini-3.8-flash',
                contents=user_request,
                config={
                    'system_instruction': system_prompt,
                }
            )
            return response.text.strip()
        except Exception as e:
            error_msg = str(e)
            # אם מדובר בעומס (503) או חריגה זמנית (429), ממתינים ומנסים שוב אוטומטית
            if ("503" in error_msg or "429" in error_msg) and attempt < max_retries - 1:
                time.sleep(2 * (attempt + 1))  # ממתין 2 שניות בניסיון ראשון, 4 שניות בשני
                continue
            return f"שגיאה בתקשורת עם ה-AI: {e}"

# בניית ממשק ה-Gradio
demo = gr.Interface(
    fn=translate_to_cli,
    inputs=gr.Textbox(label="בקשה בשפה טבעית (לדוגמה: צור תיקייה בשם projects)"),
    outputs=gr.Textbox(label="פקודת CLI לטרמינל"),
    title="Natural Language to CLI Translator",
    description="הקלידו הנחיה אנושית וקבלו בחזרה את פקודת ה-PowerShell המדויקת."
)

if __name__ == "__main__":
    demo.launch()