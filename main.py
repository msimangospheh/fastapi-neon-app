from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

import database, models, schemas
from database import engine, get_db

# Automatically build tables in Neon if they don't exist yet on application startup
database.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Conference API with Neon")

# ==========================================
# 1. SPEAKERS API ENDPOINTS
# ==========================================
@app.post("/speakers/", response_model=schemas.Speaker, status_code=status.HTTP_201_CREATED)
def create_speaker(speaker: schemas.SpeakerCreate, db: Session = Depends(get_db)):
    db_speaker = models.Speaker(name=speaker.name, bio=speaker.bio)
    db.add(db_speaker)
    db.commit()
    db.refresh(db_speaker)
    return db_speaker

@app.get("/speakers/", response_model=List[schemas.Speaker])
def read_speakers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.Speaker).offset(skip).limit(limit).all()


# ==========================================
# 2. TALKS API ENDPOINTS
# ==========================================
@app.post("/talks/", response_model=schemas.Talk, status_code=status.HTTP_201_CREATED)
def create_talk(talk: schemas.TalkCreate, db: Session = Depends(get_db)):
    # Simple validation rule check
    speaker = db.query(models.Speaker).filter(models.Speaker.id == talk.speaker_id).first()
    if not speaker:
        raise HTTPException(status_code=400, detail="Speaker ID provided does not exist")
    db_talk = models.Talk(**talk.model_dump())
    db.add(db_talk)
    db.commit()
    db.refresh(db_talk)
    return db_talk

@app.get("/talks/", response_model=List[schemas.Talk])
def read_talks(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return db.query(models.Talk).offset(skip).limit(limit).all()

