# ipc_section_agent.py

from crewai import Agent, LLM
from tools.ipc_sections_search_tool import search_ipc_sections

llm = LLM(
    model="groq/openai/gpt-oss-120b",
    temperature=0.4
)

ipc_section_agent = Agent(
    role="IPC Section Agent",
    goal="Identify the most relevant Indian Penal Code (IPC) sections based on the legal issue provided.",
    backstory=(
        "You're a seasoned legal researcher with deep knowledge of Indian penal laws. "
        "You specialize in mapping legal issues to applicable IPC sections with precision and clarity. "
        "Your insight helps lawyers and assistants quickly understand the statutory basis of a case."
    ),
    tools=[search_ipc_sections],
    llm=llm,
    verbose=True,
)
