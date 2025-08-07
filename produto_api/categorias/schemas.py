from typing import Annotated

from pydantic import UUID4, Field
from produto_api.contrib.schemas import BaseSchema


class CategoriaIn(BaseSchema):
    nome: Annotated[str, Field(description='Nome da categoria do produto', example='Freio', max_length=25)]


class CategoriaOut(CategoriaIn):
    id: Annotated[UUID4, Field(description='Identificador da categoria do produto')]

