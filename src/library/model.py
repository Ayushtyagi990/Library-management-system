from pydantic import BaseModel
from sqlmodel import SQLModel, Field, Relationship
from datetime import date


class Address(SQLModel, table = True):
    id : int | None = Field(default = None, primary_key = True)
    city : str | None = Field(default  = None)
    state : str | None = Field(default  = None)
    country : str | None = Field(default  = None)
    pincode : int | None = Field(default  = None)
    latitude : float | None = Field(default  = None)
    longitude : float |  None = Field(default = None)


class Library(SQLModel, table = True):
    id : int | None =  Field(default =  None, primary_key = True)
    name : str | None  = Field(default  = None)
    email : str | None = Field(default = None)
    phone : int | None  = Field(default  = None)
    address_id: int | None = Field(default=None, foreign_key="address.id")
    address : Address | None = Relationship()
    total_seat : int | None = Field(default = None)
    available_seat : int | None = Field(default = None)


class Author(SQLModel, table = True):
    id : int | None = Field(default = None, primary_key = True)
    name : str | None = Field(default  = None)
    

class Category(SQLModel, table = True):
    id : int | None = Field(default = None, primary_key = True)
    name : str | None = Field(default  = None)
    

class Publisher(SQLModel, table = True):
    id : int | None = Field(default = None, primary_key = True)
    name : str  | None = Field(default  = None) 
    email : str | None = Field(default  = None)
    address : str | None = Field(default = None)
   

class Book(SQLModel, table= True):
    id : int | None = Field(default = None, primary_key = True)
    name : str | None = Field(default = None)
    title : str | None = Field(default = None)	
    author_id: int | None = Field(default=None, foreign_key="author.id")
    author	: Author | None = Relationship()
    publisher_id: int | None = Field(default=None, foreign_key="publisher.id")
    publisher : Publisher | None = Relationship()
    language   : str | None = Field(default = None)
    price   : int | None = Field(default = None)
    total_books : int | None = Field(default  = None)
    available_books : int | None = Field(default = None)

class Language(SQLModel, table = True):
    id : int  | None = Field(default = None, primary_key = True)
    name : str | None = Field(default = None)
    book_id: int | None = Field(default=None, foreign_key="book.id")
    book : Book | None = Relationship()


class Course(SQLModel, table  = True):
     id : int | None = Field(default = None, primary_key = True)
     name : str | None = Field(default = None)


class Year(SQLModel, table = True):
     id : int | None = Field(default = None, primary_key = True)
     name : str | None  = Field(default = None)
     sem: int | None = Field(default  = None)


class Student(SQLModel, table = True):
    id : int | None  = Field(default = None, primary_key = True)
    name : str | None = Field(default  = None)
    email : str | None = Field(default = None)
    phone : int | None =  Field(default  = None)
    address : str | None = Field(default  = None)
    payment_Date : date | None = Field(default  = None)
    course_id: int | None = Field(default=None, foreign_key="course.id")
    course  : Course  | None   = Relationship()


class Librarian(SQLModel, table = True):
    id : int | None  = Field(default = None, primary_key = True)
    name : str | None = Field(default = None)
    email  :str | None = Field(default  = None)
    phone : int | None = Field(default  = None)
    address : str | None = Field(default = None)
    joining_date : date | None = Field(default = None)


class Issue(SQLModel, table  = True):
    id : int | None  = Field(default = None, primary_key = True)
    student_id: int | None = Field(default=None, foreign_key="student.id")
    student: Student = Relationship()
    book_id: int | None = Field(default=None, foreign_key="book.id")
    book : Book | None = Relationship()
    issue_date	: date | None  = Field(default = None)
    due_date	: date  | None = Field(default  = None)
    return_date	: date | None = Field(default = None)
    status : str  | None = Field(default  = None)


class Penalty(SQLModel, table  = True):
     id : int | None  = Field(default = None, primary_key = True)
     student_id: int | None = Field(default=None, foreign_key="student.id")
     student: Student = Relationship()
     issue_id: int | None = Field(default=None, foreign_key="issue.id")
     issue : Issue | None  = Relationship()
     amount : int | None = Field(default  = None)


class Fee(SQLModel, table = True):
    id : int | None = Field(default  = None, primary_key = True)
    year_id: int | None = Field(default=None, foreign_key="year.id")
    year: Year | None = Relationship()
    student_id: int | None = Field(default=None, foreign_key="student.id")
    student : Student| None = Relationship()
    penalty_id: int | None = Field(default=None, foreign_key="penalty.id")
    penalty : Penalty | None  = Relationship()
    payment_status: bool | None  = Field(default=None)



class Payment(SQLModel, table  = True):
    id : int | None = Field(default  = None, primary_key = True)
    refrence_id : int | None = Field(default  = None)
    payment_Date : date | None = Field(default = None)
    type : str | None = Field(default = None)
    methods: str | None = Field(default = None)


