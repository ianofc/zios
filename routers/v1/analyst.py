from fastapi import APIRouter, UploadFile, File
from core.zios import ZiosOrchestrator

router = APIRouter()

@router.post("/analyze/{doc_type}")
async def analyze_document(doc_type: str, file: UploadFile = File(...)):
    """
    O Analista que vê o que você não vê.
    Filtra dados friamente para encontrar falhas e oportunidades.
    """
    zios = ZiosOrchestrator("ian_master")
    content = await file.read()
    
    # Contexto de Especialista vindo dos prompts de Instagram que você enviou
    expert_frames = {
        "estratega": "Atue como Estrategista Chefe. Analise riscos, gargalos e alavancas.",
        "resolvador": "Atue como solucionador profissional. Identifique causa raiz e apresente soluções.",
        "copywriter": "Atue como Copywriter de Elite. Crie textos claros, humanos e persuasivos.",
        "juridico": "Analise prazos e riscos processuais com base na lei."
    }
    
    frame = expert_frames.get(doc_type, "Analista Estratégico 24h.")
    
    analysis = zios.process(
        input_data=f"FRAME: {frame}\nCONTEÚDO: {content.decode('utf-8', errors='ignore')}",
        context={"mode": "deep_analysis", "doc_type": doc_type}
    )
    
    return {"analysis": analysis}