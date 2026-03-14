from fastapi import FastAPI, File, UploadFile, HTTPException

app = FastAPI(title="PDF Processing API")

@app.post("/upload-pdf/")
async def upload_pdf(file: UploadFile = File(...)):
    # Validate that the uploaded file is a PDF
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are allowed.")
    
    # Read the file contents (optional, depends on what you want to do with it)
    contents = await file.read()
    
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "size_bytes": len(contents),
        "message": "PDF uploaded successfully!"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
