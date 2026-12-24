from fastapi import APIRouter
from .schemas import ElovichModelInput 

adsorption_routes = APIRouter(tags=["Adsorption"]) 

# receber lista t e q_t 
# calcular a e b 


@adsorption_routes.post("/elovich")
async def elovich_model():
    print("E")


