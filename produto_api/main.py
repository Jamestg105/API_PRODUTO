from fastapi import FastAPI
from produto_api.routers import api_router

app = FastAPI(title='ProdutoAPI')
app.include_router(api_router)
