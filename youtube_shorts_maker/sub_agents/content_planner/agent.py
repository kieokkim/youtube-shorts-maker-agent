from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from .prompt import CONTENT_PLANNER_DESCRIPTION, CONTENT_PLANNER_PROMPT
from pydantic import BaseModel, Field
from typing import List

MODEL = LiteLlm(model="openai/gpt-4o")

class SceneOutput(BaseModel):

    id: int = Field(description="Scene ID Number")
    narration: str = Field(description="What the narrator of this scene should say")
    visual_description: str = Field(description="Detailed description for image generation")
    embedded_text: str = Field(description="Text overlay for the image")
    embedded_text_location: str = Field(description="Where to position the text on the image (i.e 'top center','bottom left', 'middle right', 'center')")
    duration: int = Field(description="Duration in seconds for this scene")

class ContentPlanOutput(BaseModel):

    topic: str
    total_duration: int
    scenes: List[SceneOutput]

content_planner_agent = Agent(
    name="ContentPlannerAgent",
    description=CONTENT_PLANNER_DESCRIPTION,
    instruction=CONTENT_PLANNER_PROMPT,
    model=MODEL,
    output_schema=ContentPlanOutput,
    output_key="content_planner_output"
)