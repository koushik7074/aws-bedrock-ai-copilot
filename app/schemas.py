from pydantic import BaseModel, Field
from typing import Optional

# ─────────────────────────────────────────
# REQUEST SCHEMAS  (what the API accepts)
# ─────────────────────────────────────────

class AskRequest(BaseModel):
    question: str = Field(
        ...,                        # ... means required
        min_length=3,
        max_length=1000,
        description="Question to ask the AI"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "question": "What is AWS Bedrock?"
            }
        }


class AskDocumentRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=3,
        max_length=1000,
        description="Question to ask about the document"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "question": "What are the key findings in this document?"
            }
        }


# ─────────────────────────────────────────
# RESPONSE SCHEMAS  (what the API returns)
# ─────────────────────────────────────────

class AskResponse(BaseModel):
    answer: str = Field(..., description="AI generated answer")
    question: str = Field(..., description="Original question echoed back")

    class Config:
        json_schema_extra = {
            "example": {
                "question": "What is AWS Bedrock?",
                "answer": "AWS Bedrock is a fully managed service..."
            }
        }


class SummarizeResponse(BaseModel):
    summary: str = Field(..., description="AI generated summary")
    filename: str = Field(..., description="Name of the uploaded file")
    char_count: int = Field(..., description="Character count of original document")

    class Config:
        json_schema_extra = {
            "example": {
                "summary": "This document covers...",
                "filename": "report.txt",
                "char_count": 4523
            }
        }


class AskDocumentResponse(BaseModel):
    answer: str = Field(..., description="AI generated answer")
    question: str = Field(..., description="Original question echoed back")
    filename: str = Field(..., description="Name of the uploaded file")

    class Config:
        json_schema_extra = {
            "example": {
                "answer": "The document states that...",
                "question": "What are the key findings?",
                "filename": "report.txt"
            }
        }


class HealthResponse(BaseModel):
    status: str
    model: str
    region: str