from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
import torch
import pickle
import numpy as np
from recommender_item_based import get_recs

router = APIRouter()

# ==========================================
# LOAD MODELS (Load once at startup)
# ==========================================

# ---- CF MODEL ----
# with open("models/item_similarity.pkl", "rb") as f:
#     item_similarity = pickle.load(f)

# with open("models/user_history.pkl", "rb") as f:
#     user_history = pickle.load(f)

# ---- GRU4REC MODEL ----
# device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# gru_model = torch.load("models/gru4rec_model.pt", map_location=device)
# gru_model.eval()

# with open("models/itemidmap.pkl", "rb") as f:
#     itemidmap = pickle.load(f)

# reverse_itemmap = {v: k for k, v in itemidmap.items()}


# ==========================================
# REQUEST SCHEMA
# ==========================================

class SessionRequest(BaseModel):
    session_items: list[int]
    top_k: int = 5


# ==========================================
# CF RECOMMENDATION FUNCTION
# ==========================================

def recommend_cf(user_id, top_k=5):
    recs = get_recs(user_id, top_k)
    # if user_id not in user_history:
    #     return []

    # user_items = user_history[user_id]

    # scores = {}

    # for item in user_items:
    #     similar_items = item_similarity.get(item, [])

    #     for sim_item, sim_score in similar_items:
    #         if sim_item in user_items:
    #             continue

    #         scores[sim_item] = scores.get(sim_item, 0) + sim_score

    # ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    return recs


# ==========================================
# GRU4REC RECOMMENDATION FUNCTION
# ==========================================

# def recommend_gru(session_items, top_k=5):
    # mapped_items = []

    # for item in session_items:
    #     if item in itemidmap:
    #         mapped_items.append(itemidmap[item])

    # if len(mapped_items) == 0:
    #     return []

    # input_seq = torch.tensor(mapped_items, dtype=torch.long).unsqueeze(0).to(device)

    # with torch.no_grad():
    #     scores = gru_model(input_seq)

    # # Handle possible shape variations
    # if isinstance(scores, tuple):
    #     scores = scores[0]

    # values, indices = torch.topk(scores, k=top_k)

    # indices = indices.squeeze().cpu().numpy()
    # values = values.squeeze().cpu().numpy()

    # results = []
    # for idx, score in zip(indices, values):
    #     item_id = reverse_itemmap.get(int(idx))
    #     if item_id is not None:
    #         results.append({
    #             "item_id": int(item_id),
    #             "score": float(score)
    #         })

    # return results


# ==========================================
# ROUTES
# ==========================================

# ---- CF ROUTE ----
@router.get("/recommend/cf/{user_id}")
def get_cf_recommendations(user_id: str, top_k: int = 5):
    try:
        recs = recommend_cf(user_id, top_k)

        if not recs:
            return {"message": "No recommendations found", "recommendations": []}

        return {
            "user_id": user_id,
            "recommendations": [
                {"item_id": prod, "score": float(score)}
                for prod, score in recs
            ]
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ---- GRU4REC ROUTE ----
# @router.post("/recommend/gru4rec")
# def get_gru_recommendations(request: SessionRequest):
#     try:
#         recs = recommend_gru(
#             session_items=request.session_items,
#             top_k=request.top_k
#         )

#         if not recs:
#             return {"message": "No recommendations found", "recommendations": []}

#         return {
#             "session_items": request.session_items,
#             "recommendations": recs
#         }

#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))