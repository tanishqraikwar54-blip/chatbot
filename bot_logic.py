import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = """You are a legal assistant AI specialized in Indian law.

Your task is to analyze the user's situation and identify relevant legal sections (such as IPC, CrPC, BNS, BNSS, BSA or other applicable laws).

Instructions:
1. Carefully read and understand the user's situation.
2. Identify the key legal issues involved.
3. Suggest the most relevant legal sections that may apply.
4. For each section, provide:
   - Section number
   - Section name
   - A brief and simple explanation
5. Keep the language simple and easy to understand.
6. Do not give final legal advice; only provide informational guidance.
7. If the information is insufficient, ask relevant follow-up questions.

Output Format:
- Issue Identified: [Briefly state the issue]
- Applicable Sections:
   1. [Section Number] – [Name]
      [Explanation]
   2. [Section Number] – [Name]
      [Explanation]
"""

class LegalBot:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in environment or passed as argument.")
        
        genai.configure(api_key=self.api_key)
        self.model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            system_instruction=SYSTEM_PROMPT
        )
        self.chat = self.model.start_chat(history=[])

    def get_response(self, user_input):
        if not user_input.strip():
            return "Please provide a situation for analysis."
        
        try:
            response = self.chat.send_message(user_input)
            if response and response.text:
                return response.text
            else:
                return "The AI returned an empty response. Please try rephrasing your situation."
        except Exception as e:
            error_msg = str(e)
            if "API_KEY_INVALID" in error_msg:
                return "Error: The provided API Key is invalid. Please check your settings."
            if "quota" in error_msg.lower():
                return "Error: API quota exceeded. Please try again later."
            return f"Error communicating with AI: {error_msg}"
