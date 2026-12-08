from sqlalchemy import (
    Column, Integer, String, Float,
    Date, Text, ForeignKey
)
from sqlalchemy.orm import relationship

from api.database import Base


class Education(Base):
    __tablename__ = "educations"

    education_id = Column(Integer, primary_key=True)
    school_name = Column(String(255), nullable=False)
    major = Column(String(255))
    admission_date = Column(Date, nullable=False)
    graduation_date = Column(Date)
    gpa = Column(Float)
    status = Column(String(50), nullable=False)


class Certification(Base):
    __tablename__ = "certifications"

    certification_id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    issuer = Column(String(255), nullable=False)
    acquired_date = Column(Date, nullable=False)
    expiration_date = Column(Date)
    certificate_number = Column(String(100))


class Language(Base):
    __tablename__ = "languages"

    language_id = Column(Integer, primary_key=True)
    test_name = Column(String(255), nullable=False)
    score = Column(Float)
    grade = Column(String(50))
    test_date = Column(Date, nullable=False)
    expiration_date = Column(Date)


class Award(Base):
    __tablename__ = "awards"

    award_id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    organization = Column(String(255), nullable=False)
    award_date = Column(Date, nullable=False)
    description = Column(Text)


class Experience(Base):
    __tablename__ = "experiences"

    experience_id = Column(Integer, primary_key=True)
    type = Column(String(50), nullable=False)
    title = Column(String(255), nullable=False)
    organization = Column(String(255))
    start_date = Column(Date, nullable=False)
    end_date = Column(Date)
    role = Column(String(255))
    description = Column(Text)
    achievement = Column(Text)


class Post(Base):
    __tablename__ = "posts"

    post_id = Column(Integer, primary_key=True)
    company_name = Column(String(255), nullable=False)
    position = Column(String(255), nullable=False)
    deadline = Column(Date)
    status = Column(String(50), default="지원 예정",
                    nullable=False)
    url = Column(String(2048))
    description = Column(Text)

    essays = relationship(
        "Essay",
        back_populates="post",
        cascade="all, delete-orphan"
    )


class Essay(Base):
    __tablename__ = "essays"

    essay_id = Column(Integer, primary_key=True)
    post_id = Column(
        Integer,
        ForeignKey("posts.post_id", ondelete="CASCADE"),
        nullable=False
    )
    question = Column(Text, nullable=False)
    answer = Column(Text)
    character_limit = Column(Integer)

    post = relationship(
        "Post",
        back_populates="essays"
    )