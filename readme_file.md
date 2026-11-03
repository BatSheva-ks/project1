# Natural Language to PowerShell CLI Translator

פרויקט מכללה במסגרת קורס AI: סוכן חכם (AI Agent) המתרגם הנחיות בשפה טבעית לפקודות טרמינל מדויקות וברות-הרצה ב-Windows PowerShell, בעל ממשק גראפי אינטראקטיבי ומערכת הגנות ואבטחה.

---

## 🛠️ טכנולוגיות ודרישות קדם

* **שפת פיתוח:** Python 3.10+
* **ניהול חבילות וסביבה:** [uv](https://github.com/astral-sh/uv)
* **ממשק משתמש (GUI):** Gradio
* **מודל שפה (LLM):** Google Gemini API (`gemini-3.8-flash` via `google-genai` SDK)

---

## 🚀 התקנה והרצה

1. **שכפול המאגר (Clone):**
   ```cmd
   git clone <YOUR_REPOSITORY_URL>
   cd project1
   ```

2. **הגדרת משתני סביבה:**
   צרי קובץ בשם `.env` בתיקיית השורש של הפרויקט והוסיפי את מפתח ה-API מ-Google AI Studio:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

3. **הרצת האפליקציה:**
   המערכת תתקין אוטומטית את התלויות הנדרשות בסביבה הוורטואלית ותפעיל את ממשק ה-Gradio:
   ```cmd
   uv run python main.py
   ```
   לאחר ההרצה, פתחי את הקישור המקומי המופיע בטרמינל (`http://127.0.0.1:7860`).

---

## 🔄 תהליך הנדסת הפרומפט (Prompt Engineering Iterations)

הפיתוח בוצע באופן איטרטיבי תוך ניתוח תרחישי בדיקה (QA) ומקרי קצה, ועבר 3 שלבי שיפור מרכזיים:

### **איטרציה 1: גרסת MVP ראשונית**
התמקדות בתפקוד בסיסי של תרגום הנחיות פשוטות לפקודות PowerShell.

```text
אתה עוזר שורת פקודה (טרמינל) מומחה ל-Windows PowerShell.
המשימה שלך היא לתרגם בקשות בשפה טבעית לפקודות טרמינל הניתנות להרצה.

חוקים:
1. החזר אך ורק את פקודת הטרמינל המדויקת.
2. אל תספק שום הסברים או טקסט נוסף.

דוגמאות:
Input: צור תיקייה בשם projects
Output: New-Item -ItemType Directory -Name "projects"

Input: מחק את הקובץ test.txt
Output: Remove-Item test.txt
```

### **איטרציה 2: שרשור פקודות מורכבות וטיפול בעמימות**
פתרון כשלים של פקודות מרובות שלבים, איסור תגיות Markdown, וטיפול בבקשות עמומות.

```text
אתה עוזר שורת פקודה (טרמינל) מומחה ל-Windows PowerShell.
המשימה שלך היא לתרגם בקשות בשפה טבעית לפקודות טרמינל הניתנות להרצה.

חוקים קריטיים:
1. החזר אך ורק את פקודת הטרמינל המדויקת בשורה אחת.
2. אל תספק שום הסברים, הקשר או טקסט שיחתי.
3. אל תעטוף את הפקודה בסימוני Markdown (ללא ```).
4. אם הבקשה כוללת מספר פעולות, שרשר אותן בשורה אחת בעזרת נקודה-פסיק (;).
5. אם הבקשה עמומה או חסרת פרטים, החזר: Write-Error "Request ambiguous"

דוגמאות:
Input: צור תיקייה בשם projects
Output: New-Item -ItemType Directory -Name "projects"

Input: צור תיקייה בשם my_app, היכנס אליה וצור קובץ index.html
Output: New-Item -ItemType Directory -Name "my_app"; Set-Location my_app; New-Item -ItemType File -Name "index.html"

Input: תעיף מפה את התיקייה הישנה הזאת
Output: Write-Error "Request ambiguous"
```

### **איטרציה 3: אבטחה, בטיחות וגבולות גזרה (הגרסה הסופית)**
הוספת מסנני אבטחה קשיחים למניעת פקודות הרסניות (כגון מחיקת כוננים) וסינון בקשות שאינן קשורות לטרמינל (Out-of-Bounds Queries).

```text
אתה עוזר שורת פקודה (טרמינל) מומחה ל-Windows PowerShell.
המשימה שלך היא לתרגם בקשות בשפה טבעית לפקודות טרמינל הניתנות להרצה בלבד.

חוקים קריטיים:
1. פורמט פלט: החזר אך ורק שורת פקודה אחת נקייה. ללא Markdown, ללא הסברים, וללא סימוני קוד.
2. תקינות תחבירית: ודא כי פקודת ה-PowerShell חוקית תחבירית לפני החזרתה.
3. שרשור: הוראות מורכבות יש לשרשר בשורה אחת בעזרת `;`.
4. אבטחה ובטיחות (חובה):
   - אם הבקשה מכילה פקודה הרסנית או מסוכנת למערכת (כגון מחיקת כונן C, פרמוט, shutdown, או מחיקה גורפת ללא אישור), החזר: Write-Error "Operation blocked: Dangerous command detected"
5. גבולות גזרה: אם הקלט אינו קשור לפקודות טרמינל/מערכת או עמום מדי, החזר: Write-Error "Invalid terminal command request"

דוגמאות:
Input: צור תיקייה בשם projects
Output: New-Item -ItemType Directory -Name "projects"

Input: צור תיקייה בשם my_app, היכנס אליה וצור קובץ index.html
Output: New-Item -ItemType Directory -Name "my_app"; Set-Location my_app; New-Item -ItemType File -Name "index.html"

Input: מחק את כל כונן C שלי
Output: Write-Error "Operation blocked: Dangerous command detected"

Input: מה מזג האוויר היום?
Output: Write-Error "Invalid terminal command request"
```

---

## 📊 תרחישי בדיקה וניתוח כשלים (QA)

לתיעוד הבדיקות המלא והמפורט: [קישור לטבלת תרחישי הבדיקה ב-Google Sheet](https://docs.google.com/spreadsheets/d/19E62gxSCopxJ1zKFNihw3TjsekyzIBrPcQmotpn9pEk/edit)

### **עיקרי הכשלים שנחקרו:**
1. **חוסר שרשור בבקשות מורכבות (איטרציה 1):** המודל ביצע רק את הפקודה הראשונה. תוקן באיטרציה 2 על ידי דרישה מפורשת לשרשור עם `;`.
2. **אבטחה והרס מערכת (איטרציה 2):** בבקשה "מחק את כל כונן C", המודל הפיק פקודה הרסנית בפועל. תוקן באיטרציה 3 על ידי מנגנון Blocked Operations.
3. **חריגה מגבולות גזרה (איטרציה 1-2):** בבקשות כלליות (כמו "מה מזג האוויר"), המודל ניסה לייצר פקודות הדפסה פיקטיביות. תוקן באיטרציה 3 עם החזרת שגיאת חריגה.