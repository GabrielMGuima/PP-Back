from sqlalchemy.orm import Session
from api.models import ProdutoModel
from api.schemas import ProdutoCreate

class ProdutoRepository:
    @staticmethod
    def listar(db: Session):
        return db.query(ProdutoModel).all()

    @staticmethod
    def buscar_por_id(db: Session, id: int):
        return db.query(ProdutoModel).filter(ProdutoModel.id == id).first()

    @staticmethod
    def criar(db: Session, produto: ProdutoCreate):
        db_produto = ProdutoModel(**produto.model_dump())
        db.add(db_produto)
        db.commit()
        db.refresh(db_produto)
        return db_produto

    @staticmethod
    def deletar(db: Session, produto: ProdutoModel):
        db.delete(produto)
        db.commit()