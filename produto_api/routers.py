from fastapi import APIRouter
from produto_api.fornecedor.controller import router as fornecedor
from produto_api.categorias.controller import router as categorias
from produto_api.estoque.controller import router as estoque

api_router = APIRouter()
api_router.include_router(fornecedor, prefix='/produto', tags=['produto'])
api_router.include_router(categorias, prefix='/categorias', tags=['categorias'])
api_router.include_router(estoque, prefix='/centros_distribuicao', tags=['centros_distribuicao'])