from fastapi import APIRouter,Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from markdown_it.rules_inline.backticks import regex
from starlette.responses import RedirectResponse
from api.db import collection
from bson import ObjectId
from math import ceil

from api.db import conn
from models.student import Student
from schema.student import StudentEntry,StudentList

router = APIRouter()

templates = Jinja2Templates(directory="templates")



@router.get("/add/", response_class=HTMLResponse)
async def add_student(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="add.html",
    )
@router.post("/add/")
async def add_student(request: Request):
    form = await request.form()
    formDict=dict(form)
    collection.insert_one(formDict)
    return  RedirectResponse("/",status_code=303)

@router.post("/delete/{id}")
async def delete_student(request: Request, id: str):
    collection.delete_one({"_id":ObjectId(id)})
    return RedirectResponse("/",status_code=303)

@router.get("/edit/{id}",response_class=HTMLResponse)
async def edit_student(request: Request, id: str):
    find_student=collection.find_one({"_id":ObjectId(id)})
    find_student["id"]=str(find_student["_id"])
    return templates.TemplateResponse(
        request=request,
        name="edit.html",
        context={
            "find_student":find_student
        }
    )

@router.post("/edit/{id}")
async def edit_student(request: Request, id: str):
    form = await request.form()
    formDict=dict(form)
    collection.update_one({ "_id":ObjectId(id)}, {
        "$set":{
            "name": formDict["name"],
            "age":formDict["age"],
            "branch":formDict["branch"],
            "semester":formDict["semester"],
            "CGPA":formDict["CGPA"],
        }
    })
    return RedirectResponse("/",status_code=303)

@router.get("/search")
async def listStudents(request: Request):
    search=request.query_params.get("search")
    if search:
        student=StudentList(collection.find({
            "$or":[
                {"name":{"$regex":search,"$options":"i"}},
                {"branch":{"$regex":search,"$options":"i"}},
                {"semester":{"$regex":search,"$options":"i"}},
            ]
        }))
    else:
        student=StudentList(collection.find())
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={"allStudents":student,"request":request}
    )

@router.get("/filter")
async def filter_branch(request: Request):
    branch=request.query_params.get("branch")
    if branch:
        students=StudentList(collection.find({"branch":branch}))
    else:
        students=StudentList(collection.find())
    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={"allStudents":students,"request":request}
    )
@router.get("/")
async def home(request: Request):
    page = int(request.query_params.get("page", 1))
    per_page = 10

    total_students = collection.count_documents({})
    total_pages = ceil(total_students / per_page)

    skip = (page - 1) * per_page

    students = StudentList(
        collection.find({}).skip(skip).limit(per_page)
    )

    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={
            "request": request,
            "allStudents": students,
            "page": page,
            "total_pages": total_pages
        }
    )

