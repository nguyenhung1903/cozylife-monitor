from contextlib import asynccontextmanager
from fastapi import FastAPI
from services.constructor import electronicSampler, schedulerService

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with electronicSampler.lifespan(app):
        async with schedulerService.lifespan(app):
            yield