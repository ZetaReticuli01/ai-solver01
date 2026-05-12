# import os

# def get_api_key():
#     key = os.getenv("GEMINI_API_KEY")
#     if not key:
#         raise RuntimeError("❌ GEMINI_API_KEY not set")
#     return key

# def get_editor_pos():
#     x = int(os.getenv("AI_SOLVER_X", "1100"))
#     y = int(os.getenv("AI_SOLVER_Y", "450"))
#     return (x, y)





import os

def get_api_key():
    key = os.getenv("GROQ_API_KEY")

    if not key:
        raise RuntimeError("❌ GROQ_API_KEY not set")

    return key


def get_editor_pos():
    x = int(os.getenv("AI_SOLVER_X", "1100"))
    y = int(os.getenv("AI_SOLVER_Y", "450"))

    return (x, y)

