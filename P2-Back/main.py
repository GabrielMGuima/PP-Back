from typing import List
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from api.database import engine, Base, get_db
from api.schemas import ProdutoCreate, ProdutoResponse
from api.repository import ProdutoRepository

Base.metadata.create_all(bind=engine)

app = FastAPI(title="E-commerce API Premium")

@app.get("/produtos", response_model=List[ProdutoResponse], status_code=status.HTTP_200_OK)
def listar(db: Session = Depends(get_db)):
    return ProdutoRepository.listar(db)

@app.post("/produtos", response_model=ProdutoResponse, status_code=status.HTTP_201_CREATED)
def criar(produto: ProdutoCreate, db: Session = Depends(get_db)):
    return ProdutoRepository.criar(db, produto)

@app.get("/produtos/{id}", response_model=ProdutoResponse, status_code=status.HTTP_200_OK)
def buscar(id: int, db: Session = Depends(get_db)):
    produto = ProdutoRepository.buscar_por_id(db, id)
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return produto

@app.delete("/produtos/{id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar(id: int, db: Session = Depends(get_db)):
    produto = ProdutoRepository.buscar_por_id(db, id)
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    ProdutoRepository.deletar(db, produto)