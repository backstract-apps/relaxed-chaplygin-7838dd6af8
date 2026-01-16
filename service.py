from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
import threading
import time
from loguru import logger


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_students(request: Request, db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def get_students_student_id(
    request: Request, db: Session, student_id: Union[int, float]
):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def put_students_student_id(
    request: Request, db: Session, raw_data: schemas.PutStudentsStudentId
):
    student_id: Union[int, float] = raw_data.student_id
    name: str = raw_data.name
    email: str = raw_data.email
    age: Union[int, float] = raw_data.age
    course_id: Union[int, float] = raw_data.course_id
    created_at: datetime.datetime = raw_data.created_at

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "age": age,
            "name": name,
            "email": email,
            "course_id": course_id,
            "created_at": created_at,
            "student_id": student_id,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()

        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def delete_students_student_id(
    request: Request, db: Session, student_id: Union[int, float]
):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def post_students(request: Request, db: Session, raw_data: schemas.PostStudents):
    name: str = raw_data.name
    email: str = raw_data.email
    age: Union[int, float] = raw_data.age
    course_id: Union[int, float] = raw_data.course_id
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "age": age,
        "name": name,
        "email": email,
        "course_id": course_id,
        "created_at": created_at,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    def _interval_func():
        temp = 0
        while temp < 5:
            time.sleep(5)
            logger.debug(5)
            db = SessionLocal()
            try:

                try:
                    print("Hello")
                except HTTPException:
                    raise
                except Exception as e:
                    raise HTTPException(500, str(e))

            finally:
                db.close()
            temp += 1

    _thread = threading.Thread(target=_interval_func, daemon=True)
    _thread.start()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_inserted_record": students_inserted_record},
    }
    return res
