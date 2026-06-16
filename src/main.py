import os
import io
from dotenv import load_dotenv

# Import our custom agents
from agents.researcher import ResearcherAgent
from agents.curriculum_builder import CurriculumBuilderAgent
from agents.reviewer import ReviewerAgent
from agents.assessor import AssessorAgent

def main():
    # To support "GEMINI API KEY" (with spaces) from .env using python-dotenv,
    # we can read the file, preprocess it, and load it via a stream.
    env_path = '.env'
    if os.path.exists(env_path):
        with open(env_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace GEMINI API KEY with GEMINI_API_KEY
        modified_content = content.replace("GEMINI API KEY=", "GEMINI_API_KEY=")
        
        # Load using python-dotenv from the stream
        load_dotenv(stream=io.StringIO(modified_content))
    else:
        # Fallback to standard load_dotenv
        load_dotenv()

    gemini_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GEMINI API KEY")

    if gemini_key:
        print("Setup complete. Key loaded.")
        
        # Initialize agents to verify imports and initialization
        print("\nInitializing Agents...")
        researcher = ResearcherAgent()
        curriculum_builder = CurriculumBuilderAgent()
        reviewer = ReviewerAgent()
        assessor = AssessorAgent()
        
        print(f"Loaded: {researcher.name} ({researcher.role})")
        print(f"Loaded: {curriculum_builder.name} ({curriculum_builder.role})")
        print(f"Loaded: {reviewer.name} ({reviewer.role})")
        print(f"Loaded: {assessor.name} ({assessor.role})")
        print("All agents initialized successfully.")
    else:
        print("ERROR: GEMINI API KEY  missing.")

if __name__ == "__main__":
    main()
