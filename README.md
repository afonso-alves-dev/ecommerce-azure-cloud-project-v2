# Cloud E-commerce Azure Project (Improved)

Backend API para e-commerce preparado para rodar na Azure.

## Tecnologias

- Python
- Flask
- Azure App Service
- Azure SQL
- Azure Blob Storage

## Estrutura

backend/
 ├ routes
 ├ services
 ├ models
 ├ middlewares
 └ app.py

## Executar

pip install -r requirements.txt

python backend/app.py

## Endpoints

GET /products

POST /products

{
"name":"Produto",
"price":100
}

GET /health