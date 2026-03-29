from fastapi import APIRouter, HTTPException
from services.gcs import fetch_file, parse_following, map_reduce_followers

router = APIRouter()

# Cache the data so we don't re-fetch from GCS on every request
_cache = {}

def get_cached_data():
    if "raw" not in _cache:
        _cache["raw"] = fetch_file("twitter_combined.txt")
        _cache["follower_counts"] = map_reduce_followers(_cache["raw"])
    return _cache

@router.get("/following")
def get_following():
    try:
        raw = fetch_file("twitter_combined.txt")
        data = parse_following(raw)
        return {"data": data, "count": len(data)}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/followers/count/{user_id}")
def get_follower_count(user_id: str):
    try:
        cache = get_cached_data()
        count = cache["follower_counts"].get(user_id, 0)
        return {"user_id": user_id, "follower_count": count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))