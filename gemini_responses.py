import google.generativeai as genai

genai.configure(api_key="")

def gemini_chat_response(prompt, max_words = 100):
    try:
        model = genai.GenerativeModel("gemini-1.5-pro")  
        response = model.generate_content(prompt)
        text = response.text.strip()

        text = text.replace("*", "").replace("\n\n", "\n")
        words = text.split()
        if len(words) > max_words:
            text = " ".join(words[:max_words]) + "..."

            return text
    except Exception as e:
        return f"Error: {str(e)}"