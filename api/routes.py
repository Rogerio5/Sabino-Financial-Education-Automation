import sys
from pathlib import Path
from fastapi import APIRouter, HTTPException
from api.schemas import PerguntaRequest, PerguntaResponse

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
router = APIRouter()

@router.post("/ask", response_model=PerguntaResponse)
def perguntar(request: PerguntaRequest):
    try:
        from agente import perguntar_ao_agente
        resposta = perguntar_ao_agente(request.pergunta)
        return PerguntaResponse(resposta=resposta, canal=request.canal, status="success")
    except Exception:
        raise HTTPException(status_code=503, detail="Agente indisponível")
