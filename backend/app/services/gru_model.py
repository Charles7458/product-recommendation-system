import torch
import pickle
import numpy as np

# =============================
# LOAD MODEL
# =============================

MODEL_PATH = "saved_models/gru4rec_model.pt"
MAP_PATH = "saved_models/itemidmap.pkl"

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

model = torch.load(MODEL_PATH, map_location=device)
model.eval()

# =============================
# LOAD ITEM MAP
# =============================

with open(MAP_PATH, "rb") as f:
    itemidmap = pickle.load(f)

# Reverse mapping
reverse_itemmap = {v: k for k, v in itemidmap.items()}

# =============================
# PREDICTION FUNCTION
# =============================

def predict_next_items(session_items, top_k=5):
    """
    session_items: list of original item IDs
    returns: list of (item_id, score)
    """

    # Convert to internal indices
    mapped_items = []
    for item in session_items:
        if item in itemidmap:
            mapped_items.append(itemidmap[item])

    if len(mapped_items) == 0:
        return []

    # Convert to tensor
    input_seq = torch.tensor(mapped_items, dtype=torch.long).unsqueeze(0).to(device)

    # Forward pass
    with torch.no_grad():
        scores = model(input_seq)

    # Get top K
    values, indices = torch.topk(scores, k=top_k)

    indices = indices.squeeze().cpu().numpy()
    values = values.squeeze().cpu().numpy()

    # Map back to original IDs
    recommendations = []
    for idx, score in zip(indices, values):
        item_id = reverse_itemmap.get(idx, None)
        if item_id is not None:
            recommendations.append((int(item_id), float(score)))

    return recommendations

# =============================
# TEST
# =============================

if __name__ == "__main__":
    session = [10, 25, 7]

    recs = predict_next_items(session, top_k=5)

    print("Session:", session)
    print("Recommendations:", recs)