from pydantic import BaseModel, Field, field_validator, ConfigDict
from typing import Optional

class ProdutoBase(BaseModel):
    nome: str
    preco: float = Field(..., gt=0)
    estoque: Optional[int] = 0
    ativo: Optional[bool] = True

    @field_validator('nome')
    @classmethod
    def nome_nao_vazio(cls, v: str) -> str:
        if not v.strip():
            raise ValueError('O nome do produto não pode ser vazio ou conter apenas espaços.')
        return v.strip()

class ProdutoCreate(ProdutoBase):
    pass

class ProdutoResponse(ProdutoBase):
    id: int

    # Sintaxe moderna do Pydantic V2 (Elimina o Warning do terminal)
    model_config = ConfigDict(from_attributes=True)