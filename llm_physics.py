from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel, Field
from typing import List

# -------------------------------------------------
# ENV
# -------------------------------------------------
load_dotenv()

# -------------------------------------------------
# OUTPUT SCHEMA (THIS IS THE KEY)
# -------------------------------------------------
class Update(BaseModel):
    position: List[int] = Field(..., min_length=2, max_length=2)
    integrity: float
    status: str

class StateChange(BaseModel):
    id: str
    update: Update

class PhysicsResult(BaseModel):
    state_changes: List[StateChange]
    explanation: str

# -------------------------------------------------
# LLM (STRUCTURED OUTPUT)
# -------------------------------------------------
llm = ChatGoogleGenerativeAI(
    model="gemini-3-flash-preview",
    temperature=0.0
).with_structured_output(PhysicsResult)

# -------------------------------------------------
# PROMPT
# -------------------------------------------------
prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a physics engine. You must follow the schema exactly."
    ),
    (
        "human",
        """
World state:
{world_state}

Action:
{action}

Apply the action and return the updated state.
"""
    )
])

# -------------------------------------------------
# PHYSICS FUNCTION
# -------------------------------------------------
def compute_physics(world_state: dict, action: dict) -> dict:
    chain = prompt | llm

    result: PhysicsResult = chain.invoke({
        "world_state": world_state,
        "action": action
    })

    # Convert Pydantic model → plain dict
    return result.model_dump()
