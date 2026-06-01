from fastapi import FastAPI
import uvicorn

from course import course_router


app = FastAPI(title="Course Records API")


@app.get("/")
async def welcome() -> dict:
    return {
        "message": "Course Records API Server is running."
    }


app.include_router(course_router)


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)