from typing import Annotated, Optional
from pydantic import Field, PositiveFloat
from produto_api.categorias.schemas import CategoriaIn
from produto_api.estoque.schemas import CentroDistribuicaoProduto
from produto_api.categorias.models import CategoriaModel 

from produto_api.contrib.schemas import BaseSchema, OutMixin


class Produto(BaseSchema):
    nome: Annotated[str, Field(description='Nome do fornecedor', example='Joao', max_length=50)]
    cnpj: Annotated[str, Field(description='CNPJ do fornecedor', example='00000000000000', max_length=14)]
    data: Annotated[str, Field(description='Data de cadastro do fornecedor', example=31/10/2014, max_length=10)]
    categoria_id: Annotated[CategoriaIn, Field(description='Categoria do fornecedor')]
    centro_distribuicao_id: Annotated[CentroDistribuicaoProduto, Field(description='Centro de distribuicao do fornecedor')]


class ProdutoIn(Produto):
    pass


class ProdutoOut(Produto, OutMixin):
    pass

class ProdutoUpdate(BaseSchema):
    nome: Annotated[Optional[str], Field(None, description='Nome do fornecedor', example='Joao', max_length=50)]
    data: Annotated[str, Field(description='Data de cadastro do fornecedor', example=31/10/2014, max_length=10)]