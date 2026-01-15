import logging
from core.brain import ZiosBrain
from core.memory import ZiosMemory
from core.safety import evaluate_safety

class ZiosOrchestrator:
    """O Loop de Consciência: Perceber -> Lembrar -> Adaptar -> Agir."""
    def __init__(self, user_id: str):
        self.user_id = user_id
        self.memory = ZiosMemory(user_id)
        self.brain = ZiosBrain(self.memory)

    def process(self, input_data: str, context: dict = None):
        # O Juiz Ético decide primeiro
        if not evaluate_safety(input_data):
            return "Ação bloqueada por diretrizes éticas."
        
        # O Cérebro processa com Persona Líquida e Memória
        response = self.brain.think(input_data, context)
        
        # Evolução: Guarda a experiência
        self.memory.persist(input_data, response)
        return response