import json

orders = [
    {"wo_id": "WO-1001", "equipment": "Fountain", "part": "Carbonator pump", "fault_type": "No carbonation", "minutes": 75},
    {"wo_id": "WO-1002", "equipment": "Cooler", "part": "Condenser fan", "fault_type": "Not cooling", "minutes": 50},
    {"wo_id": "WO-1003", "equipment": "Freestyle", "part": "BIB connector", "fault_type": "Flat drinks", "minutes": 40},
]

with open("orders.json", "w", encoding="utf-8") as f:
    json.dump(orders, f, indent=2, ensure_ascii=False)

with open("orders.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)

for order in loaded:
    print(f"{order['wo_id']}  {order['equipment']}  {order['fault_type']}")