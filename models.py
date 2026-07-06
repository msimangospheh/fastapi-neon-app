from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Speaker(Base):
    __tablename__ = "speakers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    bio = Column(String, nullable=True)
    
    talks = relationship("Talk", back_populates="speaker")


class Talk(Base):
    __tablename__ = "talks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    duration = Column(Integer, default=30)  # in minutes
    speaker_id = Column(Integer, ForeignKey("speakers.id"))

    speaker = relationship("Speaker", back_populates="talks")
