import json
from pathlib import Path

from fastapi import APIRouter, HTTPException

from model import Course


course_router = APIRouter()

DATA_FILE = Path(__file__).parent / "courses.json"


def read_courses() -> list[dict]:
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise HTTPException(
                status_code=500,
                detail="courses.json의 데이터는 list 형태여야 합니다."
            )

        return data

    except FileNotFoundError:
        raise HTTPException(
            status_code=500,
            detail="courses.json 파일을 찾을 수 없습니다."
        )

    except json.JSONDecodeError:
        raise HTTPException(
            status_code=500,
            detail="courses.json 파일의 JSON 형식이 올바르지 않습니다."
        )


def write_courses(data: list[dict]) -> None:
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)

    except OSError:
        raise HTTPException(
            status_code=500,
            detail="수강기록 파일 저장 중 오류가 발생했습니다."
        )


@course_router.get("/courses")
async def get_courses() -> list[dict]:
    return read_courses()


@course_router.post("/courses", status_code=201)
async def add_course(course: Course) -> dict:
    courses = read_courses()

    new_course = course.model_dump()
    courses.append(new_course)

    write_courses(courses)

    return {
        "message": "수강기록이 성공적으로 추가되었습니다.",
        "course": new_course
    }