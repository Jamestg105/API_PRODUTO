from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from produto_api.contrib.models import BaseModel
from produto_api.fornecedor.models import ProdutoModel


class CentroDistribuicaoModel(BaseModel):
    __tablename__ = 'centro_distribuicao'

    pk_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    endereco: Mapped[str] = mapped_column(String(60), nullable=False)
    proprietario: Mapped[str] = mapped_column(String(30), nullable=False)
    produto: Mapped['ProdutoModel'] = relationship(back_populates='estoque')