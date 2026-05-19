from fastapi import FastAPI
import models
import schemas

from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.post("/students")
def add_student(student: schemas.StudentCreate):

    db = SessionLocal()

    new_student = models.StudentDB(
        name=student.name,
        marks=student.marks
    )

    db.add(new_student)

    db.commit()

    db.refresh(new_student)

    db.close()

    return new_student


@app.get("/students")
def get_students():

    db = SessionLocal()

    students = db.query(models.StudentDB).all()

    db.close()

    return students