from . import BaseAgent

class ResearcherAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="Researcher Agent",
            role="Tech Education Researcher",
            goal="Research the best tech stack, market demand, and syllabus requirements for a coding bootcamp topic.",
            backstory="You are an expert curriculum researcher who stays up-to-date with industry trends, hiring demands, and student learning paths."
        )
