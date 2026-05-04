from pydantic import BaseModel, Field
from typing import List, Optional

class AnalyzeResponse(BaseModel):
    total_resumes: int
    shortlisted_count: int
    rejected_count: int
    report_file: str
    results: list

class HealthResponse(BaseModel):
    status: str
    message: str
