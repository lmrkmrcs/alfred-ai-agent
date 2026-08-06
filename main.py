import os
import math
from smolagents import ToolCallingAgent, InferenceClientModel, CodeAgent

os.environ.setdefault("HF_TOKEN", "")  # set your token: export HF_TOKEN=hf_xxx

model = InferenceClientModel()

agent = CodeAgent(
    tools=[],
    model=model,
    verbosity_level=2  # Shows what the agent is thinking
)

# The agent will write Python code to calculate this
result = agent.run("Calculate the factorial of 5")
print(f"Answer: {result}")


result = math.factorial(5)
print(result)  # Output: 120


model = InferenceClientModel()

agent = ToolCallingAgent(
    tools=[],
    model=model,
    verbosity_level=2
)

result = agent.run("What is the capital of France?")
print(f"Answer: {result}")