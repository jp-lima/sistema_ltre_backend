from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from modules.charts.routes import chart_routes
#from modules.auth.routes import auth_routes

app = FastAPI()

#app.include_router(auth_routes)
app.include_router(chart_routes)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_credentials=True,
    allow_headers=["*"],
)
