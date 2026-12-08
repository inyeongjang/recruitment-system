from fastapi import FastAPI
from api.routers import (
    education,
    certification,
    language,
    award,
    experience,
    post,
    essay
)
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI(
    title="Personal Career Management System"
)

app.include_router(education.router)
app.include_router(certification.router)
app.include_router(language.router)
app.include_router(award.router)
app.include_router(experience.router)
app.include_router(post.router)
app.include_router(essay.router)

app.mount(
    "/static",
    StaticFiles(directory="frontend"),
    name="static"
)


@app.get("/", include_in_schema=False)
async def index():
    return FileResponse("frontend/index.html")