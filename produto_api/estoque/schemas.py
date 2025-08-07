from typing import Annotated

from pydantic import Field, UUID4
from produto_api.contrib.schemas import BaseSchema


class CentroDistribuicaoIn(BaseSchema):
    nome: Annotated[str, Field(description='Nome do centro de distribuicao', example='CentroX Autopecas', max_length=20)]
    endereco: Annotated[str, Field(description='Endereço do centro de distribuicao', example='Rua X, Q02', max_length=60)]
    proprietario: Annotated[str, Field(description='Proprietario do centro de distribuicao', example='Davi', max_length=30)]


class CentroDistribuicaoProduto(BaseSchema):
    nome: Annotated[str, Field(description='Nome do centro de distribuicao', example='CentroX Autopecas', max_length=20)]


class CentroDistribuicaoOut(CentroDistribuicaoIn):
    id: Annotated[UUID4, Field(description='Identificador do centro de distribuicao')]    