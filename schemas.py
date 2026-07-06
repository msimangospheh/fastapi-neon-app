from pydantic import BaseModel
from typing import List, Optional

# --- SPEAKER SCHEMAS ---
class SpeakerBase(BaseModel):
    name: str
    bio: Optional[str] = None

class SpeakerCreate(SpeakerBase):
    pass

class Speaker(SpeakerBase):
    id: int
    class Config:
        from_attributes = True

# --- TALK SCHEMAS ---
class TalkBase(BaseModel):
    title: str
    duration: int
    speaker_id: int

class TalkCreate(TalkBase):
    pass

class Talk(TalkBase):
    id: int
    class Config:
        from_attributes = True
