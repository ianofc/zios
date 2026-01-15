class ResonanceEngine:
    """Motor de Proatividade: Decide quando o Zios deve intervir."""
    def calculate(self, utility, urgency, interruption_cost):
        score = (utility * urgency) - interruption_cost
        return score > 0.75  # Limiar de intervenção