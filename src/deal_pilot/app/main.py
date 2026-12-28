from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware
from deal_pilot.app.experiment_webhook import router as experiment_router
from deal_pilot.app.alert_webhook import router as alert_router

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_private_network=True,
    expose_headers=["x-pagination-total", "x-pagination-next", "content-location"],
)
app.include_router(experiment_router)
app.include_router(alert_router)
