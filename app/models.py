from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON
from sqlalchemy.orm import relationship
from .database import Base
import datetime

class Page(Base):
    __tablename__ = "pages"

    id = Column(Integer, primary_key=True, index=True)
    page_id = Column(String(255), unique=True, index=True)  # e.g., deepsolv
    name = Column(String(255))
    url = Column(String(500))
    linkedin_id = Column(String(255))  # LinkedIn specific id
    profile_picture = Column(String(500))
    description = Column(Text)
    website = Column(String(500))
    industry = Column(String(255))
    total_followers = Column(Integer)
    headcount = Column(Integer)
    specialties = Column(JSON)  # list of specialties
    other_fields = Column(JSON)  # any additional fields
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

    posts = relationship("Post", back_populates="page")
    employees = relationship("Employee", back_populates="page")

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    page_id = Column(Integer, ForeignKey("pages.id"))
    content = Column(Text)
    post_date = Column(DateTime)
    likes = Column(Integer)
    comments_count = Column(Integer)
    shares = Column(Integer)
    media_urls = Column(JSON)  # list of media URLs
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    page = relationship("Page", back_populates="posts")
    comments = relationship("Comment", back_populates="post")

class Comment(Base):
    __tablename__ = "comments"

    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("posts.id"))
    author_name = Column(String(255))
    author_profile = Column(String(500))
    content = Column(Text)
    comment_date = Column(DateTime)
    likes = Column(Integer)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    post = relationship("Post", back_populates="comments")

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    page_id = Column(Integer, ForeignKey("pages.id"))
    name = Column(String(255))
    position = Column(String(255))
    profile_url = Column(String(500))
    profile_picture = Column(String(500))
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

    page = relationship("Page", back_populates="employees")