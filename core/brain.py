import google.generativeai as genai
from identity.priors import get_liquid_prompt

class ZiosBrain:
    """Interface Neural com Liquid Prompting."""
    def __init__(self, memory):
        self.memory = memory
        self.model = genai.GenerativeModel('gemini-1.5-pro')

    def think(self, user_input, context):
        # Constrói a alma do momento
        liquid_prompt = get_liquid_prompt(self.memory, user_input, context)
        
        # Gera resposta adaptativa
        response = self.model.generate_content(
            f"SYSTEM_LAYER: {liquid_prompt}\nUSER: {user_input}"
        )
        return response.text