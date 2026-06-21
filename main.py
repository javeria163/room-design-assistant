import os
import json
import uuid
import urllib.parse
from datetime import datetime
from fastapi import FastAPI, File, UploadFile, Form
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, JSONResponse
from PIL import Image
import uvicorn

from vision_analyzer import analyze_room

app = FastAPI()

os.makedirs("data/uploads", exist_ok=True)
os.makedirs("data/results", exist_ok=True)

app.mount("/uploads", StaticFiles(directory="data/uploads"), name="uploads")
app.mount("/static", StaticFiles(directory="static"), name="static")


def make_search_link(item_name: str) -> str:
    """Generate a Google Shopping search URL for an item."""
    query = urllib.parse.quote(item_name)
    return f"https://www.google.com/search?tbm=shop&q={query}"


@app.get("/", response_class=HTMLResponse)
def index():
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/api/analyze")
async def analyze(file: UploadFile = File(...), mode: str = Form("improve")):
    analysis_id = str(uuid.uuid4())[:8]

    ext = file.filename.split(".")[-1] if "." in file.filename else "jpg"
    image_path = f"data/uploads/{analysis_id}.{ext}"

    with open(image_path, "wb") as f:
        content = await file.read()
        f.write(content)

    try:
        img = Image.open(image_path)
        img.thumbnail((1024, 1024))
        img.convert("RGB").save(image_path, "JPEG")
    except Exception as e:
        print(f"Resize warning: {e}")

    result = analyze_room(image_path, mode=mode)

    if result is None:
        return JSONResponse({"error": "Analysis failed. Please try another image."}, status_code=500)

    # Add search links to whichever list this mode produced
    items_key = "shopping_list" if mode == "furnish" else "recommendations"
    for rec in result.get(items_key, []):
        rec["search_link"] = make_search_link(rec["item"])

    result["analysis_id"] = analysis_id
    result["image_url"] = f"/uploads/{os.path.basename(image_path)}"
    result["created_at"] = datetime.now().isoformat()

    with open(f"data/results/{analysis_id}.json", "w") as f:
        json.dump(result, f, indent=2)

    return JSONResponse(result)


@app.get("/api/result/{analysis_id}")
def get_result(analysis_id: str):
    path = f"data/results/{analysis_id}.json"
    if not os.path.exists(path):
        return JSONResponse({"error": "Not found"}, status_code=404)
    with open(path, "r") as f:
        return JSONResponse(json.load(f))


@app.get("/share/{analysis_id}", response_class=HTMLResponse)
def share_page(analysis_id: str):
    with open("static/index.html", "r", encoding="utf-8") as f:
        html = f.read()
    html = html.replace("__SHARED_ID__", analysis_id)
    return html


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)