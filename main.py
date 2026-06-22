"""
A-Share Market Sentiment Platform — FastAPI Application
Mainline identification + Sentiment propagation analysis
"""
import os
from fastapi import FastAPI, Request, Query
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from datetime import date, timedelta

from mock_data import (
    get_market_overview, get_mainlines, get_sector_list,
    get_sector_detail, get_stock_detail, get_propagation_graph,
    get_embedding_data, get_factors_list, get_factor_data,
    SECTORS, STOCKS_POOL,
)

app = FastAPI(title="市场主线识别与情绪传播分析平台", version="1.0.0")

# Templates
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

# Static (for future CSS/JS)
static_dir = os.path.join(BASE_DIR, "static")
os.makedirs(static_dir, exist_ok=True)
app.mount("/static", StaticFiles(directory=static_dir), name="static")


# ── Template helpers ────────────────────────────────────────────

def get_context(request: Request, extra: dict = None) -> dict:
    ctx = {
        "request": request,
        "current_date": str(date.today()),
        "sectors": SECTORS,
    }
    if extra:
        ctx.update(extra)
    return ctx


# ── Pages ───────────────────────────────────────────────────────

@app.get("/", response_class=HTMLResponse)
async def page_index(request: Request):
    """首页 — 市场总览仪表盘"""
    overview = get_market_overview()
    mainlines = get_mainlines()
    sector_list = get_sector_list("heat")
    embedding = get_embedding_data("pca")
    return templates.TemplateResponse(request, "index.html", get_context(request, {
        "page": "index",
        "overview": overview,
        "mainlines": mainlines,
        "sector_list": sector_list,
        "embedding": embedding,
        "ird_top5": sorted(sector_list, key=lambda x: x["ird"], reverse=True)[:5],
    }))


@app.get("/sector", response_class=HTMLResponse)
async def page_sector_list(request: Request, sort: str = "heat"):
    """板块列表页"""
    sector_list = get_sector_list(sort)
    return templates.TemplateResponse(request, "sector_list.html", get_context(request, {
        "page": "sector",
        "sector_list": sector_list,
        "current_sort": sort,
    }))


@app.get("/sector/{sector_code}", response_class=HTMLResponse)
async def page_sector_detail(request: Request, sector_code: str):
    """板块详情页"""
    detail = get_sector_detail(sector_code)
    return templates.TemplateResponse(request, "sector.html", get_context(request, {
        "page": "sector",
        "sector": detail,
    }))


@app.get("/stock", response_class=HTMLResponse)
async def page_stock_search(request: Request, q: str = Query("")):
    """个股搜索"""
    results = [s for s in STOCKS_POOL if q.upper() in s["code"].upper() or q in s["name"]] if q else STOCKS_POOL[:10]
    return templates.TemplateResponse(request, "stock_list.html", get_context(request, {
        "page": "stock",
        "stocks": results,
        "query": q,
    }))


@app.get("/stock/{stock_code}", response_class=HTMLResponse)
async def page_stock_detail(request: Request, stock_code: str):
    """个股透视页"""
    detail = get_stock_detail(stock_code)
    return templates.TemplateResponse(request, "stock.html", get_context(request, {
        "page": "stock",
        "stock": detail,
    }))


@app.get("/propagation", response_class=HTMLResponse)
async def page_propagation(request: Request, sector_code: str = Query("AI_COMPUTE")):
    """情绪传播图页"""
    graph = get_propagation_graph(sector_code=sector_code)
    return templates.TemplateResponse(request, "propagation.html", get_context(request, {
        "page": "propagation",
        "graph": graph,
        "current_sector": sector_code,
        "sectors": SECTORS,
    }))


@app.get("/factors", response_class=HTMLResponse)
async def page_factors(request: Request):
    """因子实验室"""
    factors = get_factors_list()
    return templates.TemplateResponse(request, "factors.html", get_context(request, {
        "page": "factors",
        "factors": factors,
    }))


# ── REST API Endpoints ──────────────────────────────────────────

@app.get("/api/v1/market/overview")
async def api_market_overview(date: str = Query(None)):
    return JSONResponse(get_market_overview(date))


@app.get("/api/v1/market/mainlines")
async def api_market_mainlines(date: str = Query(None), top: int = Query(5)):
    lines = get_mainlines(date)
    return JSONResponse(lines[:top])


@app.get("/api/v1/sector/list")
async def api_sector_list(date: str = Query(None), sort: str = Query("heat")):
    return JSONResponse(get_sector_list(sort))


@app.get("/api/v1/sector/{sector_code}")
async def api_sector_detail(sector_code: str, date: str = Query(None)):
    return JSONResponse(get_sector_detail(sector_code))


@app.get("/api/v1/stock/{stock_code}")
async def api_stock_detail(stock_code: str, date: str = Query(None)):
    return JSONResponse(get_stock_detail(stock_code))


@app.get("/api/v1/graph/propagation")
async def api_propagation(sector: str = Query(None), date_from: str = Query(None),
                          date_to: str = Query(None)):
    return JSONResponse(get_propagation_graph(sector, date_from, date_to))


@app.get("/api/v1/graph/embedding")
async def api_embedding(date: str = Query(None), method: str = Query("pca")):
    return JSONResponse(get_embedding_data(method))


@app.get("/api/v1/factors/list")
async def api_factors_list():
    return JSONResponse(get_factors_list())


@app.get("/api/v1/factors/{factor_id}/data")
async def api_factor_data(factor_id: str, date_from: str = Query(None), date_to: str = Query(None)):
    return JSONResponse(get_factor_data(factor_id))


# ── Health ──────────────────────────────────────────────────────

@app.get("/health")
async def health():
    return {"status": "ok", "app": "sentiment-platform"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
