from enum import Enum
from pydantic import BaseModel, Field, ConfigDict

class Seniority(str, Enum):
    Junior = "junior"
    Mid = "mid" 
    Senior = "senior"
    Lead = "lead"
    unknown = "unknown"

class JobPosting(BaseModel):
    model_config = ConfigDict(extra="forbid")
    title: str = Field(description="Job title as written in the posting")
    company: str | None = Field(default=None, description="Company name as written in the posting")
    required_skills: list[str] = Field(default_factory=list, description="Hard skills explicitly required, as short names (1-3 words), e.g. 'Python', 'Docker', 'AWS'. No sentences.")
    nice_to_have_skills: list[str] = Field(default_factory=list, description="Skills marked as preferred or a plus, as short names (1-3 words). No sentences.")
    min_years_experience: float | None = Field(default=None, ge=0, description="Minimum years of experience required for the job")
    education: str | None = Field(default=None, description="Education requirements as written in the posting")
    languages: list[str] = Field(default_factory=list, description="Language requirements as written in the posting")
    seniority: Seniority = Field(default=Seniority.unknown, description="Seniority level of the job posting")

class CVProfile(BaseModel):
    name: str = Field(description="Name of the candidate")
    skills: list[str] = Field(default_factory=list, description="Hard skills the candidate has, as short names (1-3 words), e.g. 'Python', 'FastAPI', 'PyTorch'. No sentences.")
    years_experience: float | None = Field(default=None, ge=0, description="Total years of professional experience; null if not stated")
    education: list[str] = Field(default_factory=list, description="Education details as mentioned in the CV")
    languages: list[str] = Field(default_factory=list, description="Language proficiency as mentioned in the CV")
    seniority: Seniority = Field(default=Seniority.unknown, description="Seniority level of the candidate as inferred from the CV")