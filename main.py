from fastapi import FastAPI, Depends, HTTPException
from slowapi.middleware import SlowAPIMiddleware
from slowapi.errors import RateLimitExceeded
from fastapi.responses import JSONResponse

from data_collector import get_market_data
from ai_analysis import analyze_data
from auth import verify_user
from rate_limiter import limiter

app = FastAPI()

# Add middleware
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)

@app.exception_handler(RateLimitExceeded)
def rate_limit_handler(request, exc):
    return JSONResponse(status_code=429, content={"detail": "Rate limit exceeded"})

@app.get("/analyze/{sector}")
@limiter.limit("5/minute")
async def analyze_sector(sector: str, user=Depends(verify_user)):
    try:
        data = get_market_data(sector)
        report = analyze_data(sector, data)

        return {
            "sector": sector,
            "report": report
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))