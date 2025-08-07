from datetime import datetime
from uuid import uuid4
from fastapi import APIRouter, Body, HTTPException, status
from pydantic import UUID4

from produto_api.fornecedor.schemas import ProdutoIn, ProdutoOut, ProdutoUpdate
from produto_api.fornecedor.models import ProdutoModel
from produto_api.categorias.models import CategoriaModel
from produto_api.estoque.models import CentroDistribuicaoModel

from produto_api.contrib.dependencies import DatabaseDependency
from sqlalchemy.future import select

router = APIRouter()

@router.post(
    '/', 
    summary='Criar um novo fornecedor',
    status_code=status.HTTP_201_CREATED,
    response_model=ProdutoOut
)
async def post(
    db_session: DatabaseDependency, 
    produto_in: ProdutoIn = Body(...)
):
    categoria_nome = produto_in.categoria_produto.nome
    centro_distribuicao_nome = produto_in.estoque.nome

    categoria_produto = (await db_session.execute(
        select(CategoriaModel).filter_by(nome=categoria_nome))
    ).scalars().first()
    
    if not categoria_produto:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail=f'A categoria do produto {categoria_nome} não foi encontrada.'
        )
    
    estoque = (await db_session.execute(
        select(CentroDistribuicaoModel).filter_by(nome=centro_distribuicao_nome))
    ).scalars().first()
    
    if not estoque:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail=f'O centro de distribuicao {centro_distribuicao_nome} não foi encontrado.'
        )
    try:
        produto_out = ProdutoOut(id=uuid4(), created_at=datetime.utcnow(), **produto_in.model_dump())
        produto_model = ProdutoModel(**produto_out.model_dump(exclude={'categoria_produto', 'estoque'}))

        produto_model.categoria_id = categoria_produto.pk_id
        produto_model.centro_ditribuicao_id = estoque.pk_id
        
        db_session.add(produto_model)
        await db_session.commit()
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, 
            detail='Ocorreu um erro ao inserir os dados no banco'
        )

    return produto_out


@router.get(
    '/', 
    summary='Consultar todos os Produtos',
    status_code=status.HTTP_200_OK,
    response_model=list[ProdutoOut],
)
async def query(db_session: DatabaseDependency) -> list[ProdutoOut]:
    Produtos: list[ProdutoOut] = (await db_session.execute(select(ProdutoModel))).scalars().all()
    
    return [ProdutoOut.model_validate(fornecedor) for fornecedor in Produtos]


@router.get(
    '/{id}', 
    summary='Consulta um Produto pelo id',
    status_code=status.HTTP_200_OK,
    response_model=ProdutoOut,
)
async def get(id: UUID4, db_session: DatabaseDependency) -> ProdutoOut:
    fornecedor: ProdutoOut = (
        await db_session.execute(select(ProdutoModel).filter_by(id=id))
    ).scalars().first()

    if not fornecedor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f'Produto não encontrado no id: {id}'
        )
    
    return fornecedor


@router.patch(
    '/{id}', 
    summary='Editar um Produto pelo id',
    status_code=status.HTTP_200_OK,
    response_model=ProdutoOut,
)
async def patch(id: UUID4, db_session: DatabaseDependency, Produto_up: ProdutoUpdate = Body(...)) -> ProdutoOut:
    fornecedor: ProdutoOut = (
        await db_session.execute(select(ProdutoModel).filter_by(id=id))
    ).scalars().first()

    if not fornecedor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f'Produto não encontrado no id: {id}'
        )
    
    Produto_update = Produto_up.model_dump(exclude_unset=True)
    for key, value in Produto_update.items():
        setattr(fornecedor, key, value)

    await db_session.commit()
    await db_session.refresh(fornecedor)

    return fornecedor


@router.delete(
    '/{id}', 
    summary='Deletar um Produto pelo id',
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete(id: UUID4, db_session: DatabaseDependency) -> None:
    fornecedor: ProdutoOut = (
        await db_session.execute(select(ProdutoModel).filter_by(id=id))
    ).scalars().first()

    if not fornecedor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f'Produto não encontrado no id: {id}'
        )
    
    await db_session.delete(fornecedor)
    await db_session.commit()
