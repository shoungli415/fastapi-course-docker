from typing import Literal

from pydantic import BaseModel, Field


class Course(BaseModel):
    course_name: str = Field(..., min_length=1)
    year: str = Field(..., pattern=r"^\d{4}$")
    semester: Literal["1", "2"]
    grade: str = Field(..., min_length=1)