from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_
from typing import List, Optional
from ..database import get_db
from ..models import Page, Post, Employee
from ..schemas import Page as PageSchema, PageDetail, PageFilter, PaginatedResponse, Post as PostSchema, Employee as EmployeeSchema
from ..scraper import scrape_and_store
import asyncio

router = APIRouter()

@router.get("/pages/{page_id}", response_model=PageDetail)
async def get_page_details(page_id: str, db: Session = Depends(get_db)):
    page = db.query(Page).filter(Page.page_id == page_id).first()
    if not page:
        # Scrape and store
        try:
            page = await asyncio.get_event_loop().run_in_executor(None, scrape_and_store, page_id)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Failed to scrape page: {str(e)}")
    
    # Load relationships
    page.posts = db.query(Post).filter(Post.page_id == page.id).limit(15).all()
    page.employees = db.query(Employee).filter(Employee.page_id == page.id).all()
    return page

@router.get("/pages", response_model=PaginatedResponse)
def get_pages(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    min_followers: Optional[int] = None,
    max_followers: Optional[int] = None,
    name: Optional[str] = None,
    industry: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Page)
    
    if min_followers is not None:
        query = query.filter(Page.total_followers >= min_followers)
    if max_followers is not None:
        query = query.filter(Page.total_followers <= max_followers)
    if name:
        query = query.filter(Page.name.ilike(f"%{name}%"))
    if industry:
        query = query.filter(Page.industry.ilike(f"%{industry}%"))
    
    total = query.count()
    items = query.offset((page - 1) * size).limit(size).all()
    
    return PaginatedResponse(items=items, total=total, page=page, size=size)

@router.get("/pages/{page_id}/posts", response_model=List[PostSchema])
def get_page_posts(page_id: str, limit: int = Query(15, ge=1, le=50), db: Session = Depends(get_db)):
    page = db.query(Page).filter(Page.page_id == page_id).first()
    if not page:
        raise HTTPException(status_code=404, detail="Page not found")
    
    posts = db.query(Post).filter(Post.page_id == page.id).limit(limit).all()
    return posts

@router.get("/pages/{page_id}/employees", response_model=List[EmployeeSchema])
def get_page_employees(page_id: str, db: Session = Depends(get_db)):
    page = db.query(Page).filter(Page.page_id == page_id).first()
    if not page:
        raise HTTPException(status_code=404, detail="Page not found")
    
    employees = db.query(Employee).filter(Employee.page_id == page.id).all()
    return employees