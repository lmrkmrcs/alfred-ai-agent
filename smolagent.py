# ================================================
# COMPLETE SMOLAGENTS AGENT
# ================================================

from smolagents import CodeAgent, tool, LiteLLMModel
import gradio as gr

# ---------- CUSTOM TOOLS ----------

@tool
def calculator(expression: str) -> str:
    """
    Calculates a math expression.
    
    Args:
        expression: Math like '5 + 3' or '10 * 2'
    
    Returns:
        The result
    """
    try:
        return str(eval(expression))
    except:
        return "Error in calculation"

@tool
def get_time() -> str:
    """
    Gets current date and time.
    
    Returns:
        Current date and time
    """
    from datetime import datetime
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@tool
def translate_to_malay(text: str) -> str:
    """
    Translates English text to Malay (simple version).
    
    Args:
        text: English text to translate
    
    Returns:
        Malay translation
    """
    # Simple dictionary (real app would use API)
    translations = {
        "hello": "halo",
        "thank you": "terima kasih",
        "good morning": "selamat pagi",
        "how are you": "apa khabar"
    }
    return translations.get(text.lower(), f"Translation for '{text}' not found")

# ---------- CREATE AGENT ----------

model = LiteLLMModel(model_id="ollama/qwen2.5-coder:7b")  # Local model

agent = CodeAgent(
    tools=[calculator, get_time, translate_to_malay],
    model=model,
    verbosity_level=1
)

# ---------- GRADIO INTERFACE ----------

def chat(message, history):
    try:
        response = agent.run(message)
        return str(response)
    except Exception as e:
        return f"Error: {str(e)}"

demo = gr.ChatInterface(
    fn=chat,
    title="🤖 My smolagents Agent",
    description="I can calculate, tell time, and translate!",
    examples=[
        "What is 25 * 4?",
        "What time is it now?",
        "Translate 'thank you' to Malay"
    ]
)

demo.launch()