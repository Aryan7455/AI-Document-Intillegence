from fastapi import FastAPI, UploadFile, File
import os
# from isort import file
import pymupdf4llm
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Literal, Annotated, List
import pandas as pd
from sympy import true
from model.RAG import create_embeddings2, inference,response
from model.embeddings import create_embeddings,send_chunks
from model.main2 import create_chunks,create_json
from fastapi.responses import HTMLResponse
# os.makedirs("uploads", exist_ok=True)
# os.makedirs("outputs", exist_ok=True)

app = FastAPI()
class userInput(BaseModel):
    prompt:Annotated[str, Field(description="prompt for the model according to your requirement")]
    question:Annotated[str, Field(description="user's question related to the document")]
    


@app.get("/", response_class=HTMLResponse)
def home():

    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>RAG Document Intelligence</title>

        <style>
            body {
                font-family: Arial;
                background: #f0f2f6;
                text-align: center;
                padding-top: 150px;
            }

            .container {
                background: white;
                padding: 50px;
                width: 500px;
                margin: auto;
                border-radius: 15px;
            }

            button {
                background: #ff4b4b;
                color: white;
                padding: 15px 30px;
                border: none;
                border-radius: 8px;
                font-size: 18px;
                cursor: pointer;
            }

            button:hover {
                background: #d93636;
            }
        </style>
    </head>

    <body>

        <div class="container">

            <h1>RAG Document Intelligence System</h1>

            <p>Upload your documents, process them and ask questions using AI.</p>

            <a href="http://localhost:8501" target="_blank">
                <button>Open Application</button>
            </a>

        </div>

    </body>
    </html>
    """




@app.post("/upload")
async def upload_pdf(files: List[UploadFile] = File(...)):

    os.makedirs("uploaded_pdfs", exist_ok=True)
    os.makedirs("extracted_text", exist_ok=True)

    all_results = []

    for file in files:

        name = file.filename

        # Save uploaded PDF
        content = await file.read()

        pdf_path = os.path.join("uploaded_pdfs", name)

        with open(pdf_path, "wb") as f:
            f.write(content)

        # Extract PDF text
        text = pymupdf4llm.to_markdown(pdf_path)

        # Save extracted text
        text_path = os.path.join(
            "extracted_text",
            f"{os.path.splitext(name)[0]}.md"
        )

        with open(text_path, "w", encoding="utf-8") as f:
            f.write(text)

        # Read extracted content
        with open(text_path, "r", encoding="utf-8") as f:
            content = f.read()

        # Create chunks
        content_chunk = create_chunks([content])

        # Create JSON metadata
        chunks_with_metadata = create_json(
            content_chunk, content, name
        )

        # Generate embeddings
    embed = send_chunks()

    all_results.append({
            "filename": name,
            "text": chunks_with_metadata
        })

    return JSONResponse(
        status_code=200,
        content={"results": all_results}
    )
data={}
@app.post("/process")
def process(userInput: userInput):
    prompt = userInput.prompt
    while true:
        question = userInput.question
        if question == "exit":
            return JSONResponse(
                status_code=200,
                content={"message": "Exiting the application."}
            )
        else:
        
            
            
                # inference_response = inference(prompt)
            embeddings = create_embeddings2(question)
            response_data = response(prompt,
            embeddings,question)
            data[question] = response_data
                

            return JSONResponse(status_code=200, content={"embeddings": embeddings,
                                                                #   "inference_response": inference_response,
                                                            "response_data": response_data,"database":data})

    

    


