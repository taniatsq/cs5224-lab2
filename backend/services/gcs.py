from google.cloud import storage
from collections import defaultdict

BUCKET_NAME = "cs5224-niabby-lab2"

def get_gcs_client():
    return storage.Client()

def fetch_file(file_path: str) -> str:
    client = get_gcs_client()
    bucket = client.bucket(BUCKET_NAME)
    blob = bucket.blob(file_path)
    return blob.download_as_text()

def parse_following(raw_text: str) -> list:
    lines = raw_text.strip().split("\n")
    result = []
    for line in lines:
        parts = line.strip().split()
        if len(parts) == 2:
            result.append({
                "follower_id": parts[0],
                "following_id": parts[1]
            })
    return result

def map_reduce_followers(raw_text: str) -> dict:
    # MAP: emit (following_id, 1) for each line
    mapped = []
    for line in raw_text.strip().split("\n"):
        parts = line.strip().split()
        if len(parts) == 2:
            following_id = parts[1]  # uid2 is being followed
            mapped.append((following_id, 1))

    # REDUCE: sum counts per user
    reduced = defaultdict(int)
    for user_id, count in mapped:
        reduced[user_id] += count

    return dict(reduced)