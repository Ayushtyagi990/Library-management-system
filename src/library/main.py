from fastapi import FastAPI, Depends
from sqlmodel import Session, select
from sqlalchemy.orm import selectinload
from .model import Address, Library,  Category, Publisher, Book, Student, Librarian,  Issue, Penalty,  Author, Course,Fee, Year, Language,Payment
from .database import get_session

app =FastAPI()

@app.post("/address")
def create_Address(Address : Address, session : Session = Depends(get_session)):
    session.add(Address)
    session.commit()
    session.refresh(Address)
    return Address
@app.post("/Library")
def create_Library(Library : Library, session : Session = Depends(get_session)):
    session.add(Library)
    session.commit()
    session.refresh(Library)
    return Library
@app.get("/get-library")
def read_libraries(session: Session = Depends(get_session)):
    libraries = session.exec(
        select(Library).options(selectinload(Library.address)).where(Library.address_id == 1)
    ).all()
    result = []
    for lib in libraries:
        lib_data = lib.dict()
        print(lib_data)
        if lib.address:
            lib_data["address"] = lib.address.dict()
        result.append(lib_data)

    return result
@app.post("/Category")
def create_Category(Category : Category, session : Session = Depends(get_session)):
    session.add(Category)
    session.commit()
    session.refresh(Category)
    return Category
@app.post("/publisher")
def create_publisher(publisher : Publisher, session : Session = Depends(get_session)):
    session.add(publisher)
    session.commit()
    session.refresh(publisher)
    return publisher


@app.post("/Book")
def create_Book(Book : Book, session : Session = Depends(get_session)):
    session.add(Book)
    session.commit()
    session.refresh(Book)
    return Book
@app.get("/get-book")
def read_books(session: Session = Depends(get_session)):
    books = session.exec(
        select(Book).options(selectinload(Book.author)).where(Book.author_id == 1)
    ).all()
    result = []
    for bok in books:
        bok_data = bok.dict()
        print(bok_data)
        if bok.author:
            bok_data["author"] = bok.author.dict()
        result.append(bok_data)

    return result

@app.post("/Author")
def create_Author(Author : Author, session : Session = Depends(get_session)):
    session.add(Author)
    session.commit()
    session.refresh(Author)
    return Author

@app.post("/Student")
def create_Student(Student : Student, session : Session = Depends(get_session)):
    session.add(Student)
    session.commit()
    session.refresh(Student)
    return Student

@app.post("/Librarian")
def create_Librarian( Librarian :  Librarian, session : Session = Depends(get_session)):
    session.add(Librarian)
    session.commit()
    session.refresh(Librarian)
    return Librarian

@app.post("/Issue")
def create_Issue(Issue : Issue, session : Session = Depends(get_session)):
    session.add(Issue)
    session.commit()
    session.refresh(Issue)
    return Issue
app.get("/get-issues")
def read_issues(session: Session = Depends(get_session)):
    issues = session.exec(
        select(Issue)
        .options(selectinload(Issue.student))
        .where(Issue.student_id ==  1) 
    ).all()

    result = []
    for iss in issues:
        iss_data = Issue.dict()
        if iss.address:
            iss_data["student"] = iss.add.dict()
        result.append(iss_data)

    return result

@app.post("/ Penalty")
def create_Penalty( Penalty :  Penalty, session : Session = Depends(get_session)):
    session.add( Penalty)
    session.commit()
    session.refresh(Penalty)
    return Penalty


@app.get("/get-penalty")
def read_penalty(session: Session = Depends(get_session)):
    Penaltys = session.exec(
        select(Penalty).options(selectinload(Penalty.student)).where(Penalty.student_id == 5)
    ).all()
    result = []
    for pan in Penaltys:
        pan_data = pan.dict()
        print(pan_data)
        if pan.student:
            pan_data["student"] = pan.student.dict()
        result.append(pan_data)

    return result

@app.post("/Course")
def create_Course(Course :  Course, session : Session = Depends(get_session)):
    session.add(Course)
    session.commit()
    session.refresh(Course)
    return Course


@app.post("/fee")
def create_Fee(Fee :  Fee, session : Session = Depends(get_session)):
    session.add(Fee)
    session.commit()
    session.refresh(Fee)
    return Fee
@app.get("/get-fee")
def read_fees(session: Session = Depends(get_session)):
    fees = session.exec(
        select(Fee).options(selectinload(Fee.year)).where(Fee.year_id == 1)
    ).all()
    result = []
    for fee in fees:
        fee_data = fee.dict()
        print(fee_data)
        if fee.year:
            fee_data["year"] = fee.year.dict()
        result.append(fee_data)

    return result

@app.post("/year")
def create_Year(Year :  Year, session : Session = Depends(get_session)):
    session.add(Year)
    session.commit()
    session.refresh(Year)
    return Year
@app.post("/language")
def create_language(Language :  Language, session : Session = Depends(get_session)):
    session.add(Language)
    session.commit()
    session.refresh(Language)
    return Language

@app.get("/get-language")
def read_languages(session: Session = Depends(get_session)):
    Languages = session.exec(
        select(Language).options(selectinload(Language.book)).where(Language.book_id == 5)
    ).all()
    result = []
    for lan in Languages:
        lan_data = lan.dict()
        print(lan_data)
        if lan.book:
            lan_data["book"] = lan.book.dict()
        result.append(lan_data)

    return result

@app.post("/Payment")
def create_Payment(Payment :  Payment, session : Session = Depends(get_session)):
    session.add(Payment)
    session.commit()
    session.refresh(Payment)
    return Payment