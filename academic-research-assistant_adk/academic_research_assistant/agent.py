
"""Academic Research Assistant — Root Agent with Logging & Memory."""

from google.adk.agents.llm_agent import Agent
from .shared_libraries import constants
from . import prompts
from .utils.logging_config import get_agent_logger
from .utils.memory import MemoryManager
from .sub_agents.profiler_agent.agent import profiler_agent
from .sub_agents.searcher_agent.agent import searcher_agent
from .sub_agents.comparison_root_agent.agent import comparison_root_agent

logger = get_agent_logger("academic_research_assistant")
memory = MemoryManager("academic_research_memory.json")

academic_research_assistant = Agent(
    model=constants.MODEL,
    name="academic_research_assistant",
    description="An AI assistant to accelerate academic literature reviews.",
    instruction=prompts.ROOT_PROMPT,
    sub_agents=[
        comparison_root_agent,
        profiler_agent,
        searcher_agent,
    ],
)


def run_with_monitoring(input_text: str):
    """Run the agent with memory persistence and logging."""
    logger.info(f"Query received: {input_text}")

    try:
       
        context = memory.get_context()
        logger.debug(f"Loaded context: {context}")

     
        result = academic_research_assistant.run(input_text)

        memory.update_context({"last_query": input_text, "last_result": str(result)})
        memory.save()

        logger.info("Execution successful.")
        return result

    except Exception as e:
        logger.exception(f"Execution failed: {e}")
        raise

root_agent = academic_research_assistant
