import os
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.schemas import (
    AskRequest, AskResponse,
    SummarizeResponse,
    AskDocumentRequest, AskDocumentResponse,
    HealthResponse
)
from app.bedrock_client import BedrockCopilot

# ─────────────────────────────────────────
# APP INIT
# ─────────────────────────────────────────

app = FastAPI(
    title="AWS Bedrock AI Copilot",
    description="Cloud-native AI Copilot using Amazon Nova Lite on AWS Bedrock",
    version="1.0.0"
)

# allows Streamlit (running on port 8501) to call FastAPI (running on port 8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# single shared instance — created once when server starts
copilot = BedrockCopilot()


# ─────────────────────────────────────────
# ENDPOINTS
# ─────────────────────────────────────────

@app.get("/health", response_model=HealthResponse)
def health():
    """Check if the API and Bedrock connection are live"""
    return HealthResponse(
        status="ok",
        model=os.getenv("MODEL_ID"),
        region=os.getenv("REGION")
    )


@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest):
    """Ask a general question — no document needed"""
    try:
        answer = copilot.answer_question(request.question)
        return AskResponse(
            answer=answer,
            question=request.question
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/summarize", response_model=SummarizeResponse)
async def summarize(file: UploadFile = File(...)):
    """Upload a .txt or .pdf file and get a summary"""
    try:
        # validate file type
        if not file.filename.endswith((".txt", ".pdf")):
            raise HTTPException(
                status_code=400,
                detail="Only .txt and .pdf files are supported"
            )

        content = await file.read()

        # handle pdf vs txt
        if file.filename.endswith(".pdf"):
            try:
                import PyPDF2
                import io
                reader = PyPDF2.PdfReader(io.BytesIO(content))
                text = " ".join(page.extract_text() for page in reader.pages)
            except Exception:
                raise HTTPException(
                    status_code=400,
                    detail="Could not parse PDF — try a .txt file"
                )
        else:
            text = content.decode("utf-8")

        if len(text.strip()) == 0:
            raise HTTPException(
                status_code=400,
                detail="Document appears to be empty"
            )

        summary = copilot.summarize_document(text)
        return SummarizeResponse(
            summary=summary,
            filename=file.filename,
            char_count=len(text)
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/ask-document", response_model=AskDocumentResponse)
async def ask_document(
    question: str = Form(...),    # Form field — comes alongside file upload
    file: UploadFile = File(...)
):
    """Upload a document and ask a specific question about it"""
    try:
        if not file.filename.endswith((".txt", ".pdf")):
            raise HTTPException(
                status_code=400,
                detail="Only .txt and .pdf files are supported"
            )

        content = await file.read()

        if file.filename.endswith(".pdf"):
            try:
                import PyPDF2
                import io
                reader = PyPDF2.PdfReader(io.BytesIO(content))
                text = " ".join(page.extract_text() for page in reader.pages)
            except Exception:
                raise HTTPException(
                    status_code=400,
                    detail="Could not parse PDF — try a .txt file"
                )
        else:
            text = content.decode("utf-8")

        if len(text.strip()) == 0:
            raise HTTPException(
                status_code=400,
                detail="Document appears to be empty"
            )

        answer = copilot.answer_question(question, document_text=text)
        return AskDocumentResponse(
            answer=answer,
            question=question,
            filename=file.filename
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))