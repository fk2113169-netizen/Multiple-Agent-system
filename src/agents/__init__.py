import os
from google import genai
from google.genai import types

class BaseAgent:
    def __init__(self, name: str, role: str, goal: str, backstory: str = ""):
        self.name = name
        self.role = role
        self.goal = goal
        self.backstory = backstory
        
        # Load key from environment
        api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GEMINI API KEY")
        
        if api_key:
            self.client = genai.Client(api_key=api_key)
        else:
            self.client = None

    def execute(self, prompt: str, context: str = "") -> str:
        if not self.client:
            return f"Error: Client not initialized. API key missing for agent {self.name}."
            
        system_instruction = (
            f"You are the {self.name}.\n"
            f"Role: {self.role}\n"
            f"Goal: {self.goal}\n"
            f"Backstory: {self.backstory}\n"
        )
        
        contents = []
        if context:
            contents.append(f"Context / Previous outputs:\n{context}\n")
        contents.append(prompt)
        
        try:
            response = self.client.models.generate_content(
                model='gemini-2.5-flash',
                contents=contents,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction,
                    temperature=0.7,
                )
            )
            return response.text
        except Exception as e:
            return f"Agent {self.name} failed to generate content: {str(e)}"
