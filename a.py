import os

# Definição da estrutura e conteúdo dos arquivos
FILES = {
    # NÚCLEO (CORTEX)
    "core/zios.py": '''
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
''',
    
    "core/brain.py": '''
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
            f"SYSTEM_LAYER: {liquid_prompt}\\nUSER: {user_input}"
        )
        return response.text
''',

    "core/resonance.py": '''
class ResonanceEngine:
    """Motor de Proatividade: Decide quando o Zios deve intervir."""
    def calculate(self, utility, urgency, interruption_cost):
        score = (utility * urgency) - interruption_cost
        return score > 0.75  # Limiar de intervenção
''',

    # IDENTIDADE (INDIVIDUALIDADE RADICAL)
    "identity/priors.py": '''
def get_liquid_prompt(memory, user_input, context):
    """Gera o prompt sistêmico baseado em quem o usuário é."""
    user_data = memory.get_user_profile()
    return f"""
    VOCÊ É O ZIOS. 
    USUÁRIO: {user_data['name']} | PROFISSÃO: {user_data['profession']}
    ESTILO: Adapte-se radicalmente ao vocabulário do usuário.
    MISSÃO: Seja um GPS Cognitivo. Antecipe o próximo passo.
    """
''',

    # SENTIDOS (ROUTERS)
    "routers/v1/analyst.py": '''
from fastapi import APIRouter, UploadFile

router = APIRouter()

@router.post("/analyze")
async def analyze_doc(file: UploadFile, mode: str):
    """Módulo Lector: Analisa Provas, Processos, Sermões ou Exames."""
    # Lógica de extração e análise multimodal via ZiosOrchestrator
    return {"status": "Zios analisando documento...", "mode": mode}
''',

    "main.py": '''
from fastapi import FastAPI
from routers.v1 import analyst

app = FastAPI(title="ZIOS: Adaptive Life OS")

app.include_router(analyst.router, prefix="/v1")

@app.get("/")
async def health():
    return {"status": "ZIOS ONLINE", "consciousness_level": "stable"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
''',

    # INFRA E REQUISITOS
    "requirements.txt": '''
fastapi
uvicorn
google-generativeai
python-dotenv
sqlalchemy
psycopg2-binary
redis
vecs
python-multipart
''',

    "docker-compose.yml": '''
version: '3.8'
services:
  zios_app:
    build: .
    ports: ["8001:8001"]
    env_file: .env
    depends_on: [redis, db]
  redis:
    image: redis:alpine
  db:
    image: ankane/pgvector:latest
    environment:
      POSTGRES_PASSWORD: password
'''
}

def setup_zios():
    print("🚀 Iniciando Construção do ZIOS Heritage...")
    
    # Criar pastas primeiro
    directories = [
        "core", "identity", "routers/v1", "workers/integrations", 
        "db/vectors", "sandbox/runtime", "tests"
    ]
    for folder in directories:
        os.makedirs(folder, exist_ok=True)
        # Criar __init__.py para tornar pacotes Python
        with open(os.path.join(folder, "__init__.py"), "w") as f:
            pass

    # Criar arquivos com conteúdo
    for path, content in FILES.items():
        with open(path, "w", encoding="utf-8") as f:
            f.write(content.strip())
        print(f"✅ Arquivo criado: {path}")

    print("\\n💎 ESTRUTURA ZIOS POPULADA COM EXCELÊNCIA.")
    print("Próximo passo: Configure o seu arquivo .env e rode 'docker-compose up'")

if __name__ == "__main__":
    setup_zios()