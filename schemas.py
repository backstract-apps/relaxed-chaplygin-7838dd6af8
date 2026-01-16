from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Courses(BaseModel):
    course_name: str
    description: Optional[str]=None
    created_at: Optional[datetime.time]=None


class ReadCourses(BaseModel):
    course_name: str
    description: Optional[str]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True


class NumbersA(BaseModel):
    num1: Optional[Union[int, float]]=None
    num2: Optional[Union[int, float]]=None


class ReadNumbersA(BaseModel):
    num1: Optional[Union[int, float]]=None
    num2: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class NumbersB(BaseModel):
    num3: Optional[Union[int, float]]=None
    num4: Optional[Union[int, float]]=None


class ReadNumbersB(BaseModel):
    num3: Optional[Union[int, float]]=None
    num4: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Students(BaseModel):
    name: str
    email: Optional[str]=None
    age: Optional[Union[int, float]]=None
    course_id: Optional[Union[int, float]]=None
    created_at: Optional[datetime.time]=None


class ReadStudents(BaseModel):
    name: str
    email: Optional[str]=None
    age: Optional[Union[int, float]]=None
    course_id: Optional[Union[int, float]]=None
    created_at: Optional[datetime.time]=None
    class Config:
        from_attributes = True




class PutStudentsStudentId(BaseModel):
    student_id: Any = Field(...)
    name: str = Field(..., max_length=100)
    email: Optional[str]=None
    age: Optional[Any]=None
    course_id: Optional[Any]=None
    created_at: Optional[Any]=None

    class Config:
        from_attributes = True



class PostStudents(BaseModel):
    name: str = Field(..., max_length=100)
    email: Optional[str]=None
    age: Optional[Any]=None
    course_id: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetStudentsStudentIdQueryParams(BaseModel):
    """Query parameter validation for get_students_student_id"""
    student_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteStudentsStudentIdQueryParams(BaseModel):
    """Query parameter validation for delete_students_student_id"""
    student_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True
