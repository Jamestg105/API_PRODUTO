from produto_api.fornecedor.models import FornecedorModel
from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from produto_api.contrib.models import BaseModel


class CategoriaModel(BaseModel):
    __tablename__ = 'categorias'

    pk_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    fornecedor: Mapped['FornecedorModel'] = relationship(back_populates="categoria_produto")