# import pyautogui
# import time
# from PIL import ImageGrab
# import google.generativeai as genai
# import tkinter as tk
# from tkinter import Label
# import re

# from .config import get_api_key, get_editor_pos

# # ========================= CONFIG =========================
# genai.configure(api_key=get_api_key())
# model = genai.GenerativeModel('gemini-2.5-flash')

# is_processing = False
# # ========================================================


# def show_answer_popup(answer):
#     root = tk.Tk()
#     root.overrideredirect(True)
#     root.attributes("-topmost", True)
#     root.geometry("80x60+900+350")

#     label = Label(
#         root,
#         text=answer.lower(),
#         font=("Arial", 10),
#         fg="black",
#         bg="#FFFFFF"
#     )

#     label.pack(expand=True, fill="both")
#     root.after(1500, root.destroy)
#     root.mainloop()


# def reset_state():
#     global is_processing
#     is_processing = False
#     print("\n⛔ Stopped / Ready for next question\n")

# def solve_screen():
#     global is_processing

#     if is_processing:
#         print("⏳ Already processing...")
#         return

#     is_processing = True
#     print("\n📸 Capturing screen...")

#     try:
#         time.sleep(0.3)

#         img_pil = ImageGrab.grab()

#         prompt = """
# You are analyzing a screenshot of a question.

# RULES (STRICT):

# 1. If the question has options (A, B, C, D OR radio buttons):
#    - Return ONLY in format: MCQ: A or MCQ: B or MCQ: C or MCQ: D
#    - DO NOT return explanation
#    - DO NOT return code

# 2. If it is a coding problem (no options visible):
#    - Return ONLY Java code
#    - No comments
#    - No explanation

# 3. NEVER mix both outputs.

# Now analyze the image and respond.
# """

#         response = model.generate_content([prompt, img_pil])
#         result = (response.text or "").replace("```", "").strip()

#         print("\n" + "═"*60)
#         print("Gemini Output:\n")
#         print(result[:800])
#         print("═"*60 + "\n")

#         # ================= MCQ =================
#         match = re.search(r'MCQ:\s*([A-D])', result.upper())

#         if match:
#             option = match.group(1)
#             print(f"✅ Answer → {option}")
#             show_answer_popup(option)

#         # ================= CODING =================
#         else:
#             print("⌨️ Writing Java code...")

#             pos = get_editor_pos()
#             pyautogui.click(pos)
#             time.sleep(0.5)

#             pyautogui.hotkey('ctrl', 'a')
#             pyautogui.press('delete')
#             time.sleep(0.3)

#             for line in result.splitlines():
#                 pyautogui.write(line, interval=0.01)
#                 pyautogui.press('enter')

#             print("✅ Code written!")

#     except Exception as e:
#         print("❌ Error:", str(e)[:150])

#     finally:
#         is_processing = False













import pyautogui
import time
from PIL import ImageGrab
from groq import Groq
import tkinter as tk
from tkinter import Label
import re
import base64
from io import BytesIO

from .config import get_api_key, get_editor_pos

# ========================= CONFIG =========================
client = Groq(api_key=get_api_key())

is_processing = False
# ========================================================


def show_answer_popup(answer):
    root = tk.Tk()
    root.overrideredirect(True)
    root.attributes("-topmost", True)
    root.geometry("80x60+900+350")

    label = Label(
        root,
        text=answer.lower(),
        font=("Arial", 10),
        fg="black",
        bg="#FFFFFF"
    )

    label.pack(expand=True, fill="both")
    root.after(1500, root.destroy)
    root.mainloop()


def reset_state():
    global is_processing
    is_processing = False
    print("\n⛔ Stopped / Ready for next question\n")


def pil_to_base64(img):
    buffer = BytesIO()
    img.save(buffer, format="PNG")
    return base64.b64encode(buffer.getvalue()).decode("utf-8")

def solve_screen():
    global is_processing

    if is_processing:
        print("⏳ Already processing...")
        return

    is_processing = True
    print("\n📸 Capturing screen...")

    try:
        time.sleep(0.3)

        img_pil = ImageGrab.grab()
        img_base64 = pil_to_base64(img_pil)

        prompt = """
You are analyzing a screenshot of a question.

STRICT RULES:

1. If the screenshot contains MCQ options:
- Return ONLY ONE LETTER:
A
or
B
or
C
or
D

- No explanation
- No words
- No "MCQ:"
- No punctuation
- No code block
- No extra text

2. If it is a coding problem with NO visible options:
- Return ONLY Java code
- No explanation
- No comments

3. Never mix outputs.

Respond now.
"""

        response = client.chat.completions.create(
            model="meta-llama/llama-4-scout-17b-16e-instruct",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": prompt
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/png;base64,{img_base64}"
                            }
                        }
                    ]
                }
            ],
            temperature=0
        )

        result = response.choices[0].message.content.strip()

        print("\n" + "═"*60)
        print("Groq Output:\n")
        print(result[:800])
        print("═"*60 + "\n")

        match = re.search(r'^[A-D]$', result.strip().upper())

        if match:
            option = match.group(0)
            print(f"✅ Answer → {option}")
            show_answer_popup(option)

        else:
            print("⌨️ Writing Java code...")

            pos = get_editor_pos()
            pyautogui.click(pos)
            time.sleep(0.5)

            pyautogui.hotkey('ctrl', 'a')
            pyautogui.press('delete')
            time.sleep(0.3)

            for line in result.splitlines():
                pyautogui.write(line, interval=0.01)
                pyautogui.press('enter')

            print("✅ Code written!")

    except Exception as e:
        print("❌ Error:", str(e)[:150])

    finally:
        is_processing = False