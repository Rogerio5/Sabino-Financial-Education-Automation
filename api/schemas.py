from pydantic import BaseModel, Field

class PerguntaRequest(BaseModel):
    pergunta: str = Field(min_length=1, max_length=4000)
    canal: str = "api"

class PerguntaResponse(BaseModel):
    resposta: str
    canal: str
    status: str
