import json

order = {
    "wo_id": "WO-1001",
    "equipment": "Fountain",
    "part": "Carbonator pump",
    "fault_type": "No carbonation",
    "minutes": 75,
}

with open("records.json", "w", encoding="utf-8") as f:
    json.dump(order, f, indent= 2, ensure_ascii=False)
    
print("Saved 1 work order to records.json")