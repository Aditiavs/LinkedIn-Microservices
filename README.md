# LinkedIn Insights Microservice

A FastAPI-based microservice for scraping and retrieving LinkedIn page insights.

## Features

- Scrape LinkedIn company pages for details, posts, and employees
- Store data in MySQL database with proper relationships
- RESTful APIs with pagination and filtering
- Asynchronous scraping

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up MySQL database and update DATABASE_URL in app/database.py

3. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```

## API Endpoints

- `GET /api/v1/pages/{page_id}` - Get page details (scrapes if not in DB)
- `GET /api/v1/pages` - List pages with filters (followers, name, industry) and pagination
- `GET /api/v1/pages/{page_id}/posts` - Get recent posts
- `GET /api/v1/pages/{page_id}/employees` - Get employees

## Database Models

- Page: Company page information
- Post: Page posts with comments
- Employee: People working at the company

## Scraping

Uses Selenium for scraping LinkedIn pages. Note: Actual scraping may require authentication and is subject to LinkedIn's terms of service.

## Bonus Features

- AI Summary (placeholder)
- Async operations
- Caching (Redis placeholder)
- Storage (S3 placeholder)
- Docker support