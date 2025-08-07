from uuid import uuid4
from fastapi import APIRouter, Body, HTTPException, status
from pydantic import UUID4
from produto_api.estoque.schemas import CentroDistribuicaoIn, CentroDistribuicaoOut
from produto_api.estoque.models import CentroDistribuicaoModel

from produto_api.contrib.dependencies import DatabaseDependency
from sqlalchemy.future import select

router = APIRouter()

@router.post(
    '/', 
    summary='Criar um novo Centro de Distribuicao',
    status_code=status.HTTP_201_CREATED,
    response_model=CentroDistribuicaoOut,
)
async def post(
    db_session: DatabaseDependency, 
    centro_distribuicao_in: CentroDistribuicaoIn = Body(...)
) -> CentroDistribuicaoOut:
    centro_distribuicao_out = CentroDistribuicaoOut(id=uuid4(), **centro_distribuicao_in.model_dump())
    centro_distribuicao_model = CentroDistribuicaoModel(**centro_distribuicao_out.model_dump())
    
    db_session.add(centro_distribuicao_model)
    await db_session.commit()

    return centro_distribuicao_out
    
    
@router.get(
    '/', 
    summary='Consultar todos os centros de treinamento',
    status_code=status.HTTP_200_OK,
    response_model=list[CentroDistribuicaoOut],
)
async def query(db_session: DatabaseDependency) -> list[CentroDistribuicaoOut]:
    centros_treinamento_out: list[CentroDistribuicaoOut] = (
        await db_session.execute(select(CentroDistribuicaoModel))
    ).scalars().all()
    
    return centros_treinamento_out


@router.get(
    '/{id}', 
    summary='Consulta um centro de treinamento pelo id',
    status_code=status.HTTP_200_OK,
    response_model=CentroDistribuicaoOut,
)
async def get(id: UUID4, db_session: DatabaseDependency) -> CentroDistribuicaoOut:
    centro_distribuicao_out: CentroDistribuicaoOut = (
        await db_session.execute(select(CentroDistribuicaoModel).filter_by(id=id))
    ).scalars().first()

    if not centro_distribuicao_out:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f'Centro de treinamento não encontrado no id: {id}'
        )
    
    return centro_distribuicao_out