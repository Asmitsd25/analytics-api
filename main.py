from fastapi import FastAPI, Request, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from collections import defaultdict

app = FastAPI()

API_KEY = "ak_mgp8tctgiqgx001ngjdz6v8u"

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analytics")
async def analytics(request: Request, x_api_key: str = Header(None)):

    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

    data = await request.json()
    events = data.get("events", [])

    total_events = len(events)
    users = set()
    user_totals = defaultdict(float)
    revenue = 0.0

    for e in events:
        user = e.get("user")
        amount = float(e.get("amount", 0))

        users.add(user)

        if amount > 0:
            revenue += amount
            user_totals[user] += amount

    top_user = None
    if user_totals:
        top_user = max(user_totals.items(), key=lambda x: x[1])[0]

    return {
        "email": "24f1000895@ds.study.iitm.ac.in",
        "total_events": total_events,
        "unique_users": len(users),
        "revenue": revenue,
        "top_user": top_user
    }