from datetime import datetime
from sqlalchemy import DateTime, ForeignKey, Integer, String, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from produto_api.contrib.models import BaseModel

# ProdutoModel
class ProdutoModel(BaseModel):
    __tablename__ = 'produtos'

    pk_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(50), nullable=False)
    preco: Mapped[float] = mapped_column(Float, nullable=False)
    codigo_barra: Mapped[str] = mapped_column(String(13), unique=True, nullable=False)
    categoria_id: Mapped[int] = mapped_column(ForeignKey("categorias.pk_id"))
    centro_distribuicao_id: Mapped[int] = mapped_column(ForeignKey("centro_distribuicao.pk_id"))
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)


# FornecedorModel
class FornecedorModel(BaseModel):
    __tablename__ = "fornecedores"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(50), nullable=False)
    preco: Mapped[float] = mapped_column(Float, nullable=False)
    codigo_barra: Mapped[str] = mapped_column(String(13), unique=True, nullable=False)
    categoria_id: Mapped[int] = mapped_column(ForeignKey("categorias.pk_id"))
    centro_distribuicao_id: Mapped[int] = mapped_column(ForeignKey("centro_distribuicao.pk_id"))
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)

