from fastapi import FastAPI, Form
from fastapi.templating import Jinja2Templates
from starlette.requests import Request
from services.ai_service import summarize_articles
from services.news_service import get_news

app = FastAPI()

templates = Jinja2Templates(directory="templates")


@app.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.post("/analyze")
def analyze(
    request: Request,
    brand: str = Form(...)
):

    articles = get_news(brand)

    summary = summarize_articles(articles)

    return templates.TemplateResponse(
    request=request,
    name="dashboard.html",
    context={
        "brand": brand,
        "articles": articles,
        "summary": summary
    }
)