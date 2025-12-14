from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime

class PageBase(BaseModel):
    page_id: str
    name: str
    url: str
    linkedin_id: Optional[str]
    profile_picture: Optional[str]
    description: Optional[str]
    website: Optional[str]
    industry: Optional[str]
    total_followers: Optional[int]
    headcount: Optional[int]
    specialties: Optional[List[str]]
    other_fields: Optional[Dict[str, Any]]

class PageCreate(PageBase):
    pass

class Page(PageBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class PostBase(BaseModel):
    content: str
    post_date: Optional[datetime]
    likes: Optional[int]
    comments_count: Optional[int]
    shares: Optional[int]
    media_urls: Optional[List[str]]

class PostCreate(PostBase):
    pass

class Post(PostBase):
    id: int
    page_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class CommentBase(BaseModel):
    author_name: str
    author_profile: Optional[str]
    content: str
    comment_date: Optional[datetime]
    likes: Optional[int]

class CommentCreate(CommentBase):
    pass

class Comment(CommentBase):
    id: int
    post_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class EmployeeBase(BaseModel):
    name: str
    position: Optional[str]
    profile_url: Optional[str]
    profile_picture: Optional[str]

class EmployeeCreate(EmployeeBase):
    pass

class Employee(EmployeeBase):
    id: int
    page_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class PageDetail(Page):
    posts: List[Post] = []
    employees: List[Employee] = []

class PageFilter(BaseModel):
    min_followers: Optional[int] = None
    max_followers: Optional[int] = None
    name: Optional[str] = None
    industry: Optional[str] = None

class PaginatedResponse(BaseModel):
    items: List[Any]
    total: int
    page: int
    size: int