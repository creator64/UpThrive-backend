docker run --name upthrive_db -e POSTGRES_PASSWORD=mypassword -p 5432:5432 -d postgres
uvicorn main:app --reload