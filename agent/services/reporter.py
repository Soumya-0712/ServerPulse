import json

def print_snapshot(snapshot: dict) -> None:
    
    print(json.dumps(snapshot,indent = 4),flush = True)
