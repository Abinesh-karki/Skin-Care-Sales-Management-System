# read.py - Functions for reading data from files

def load_inventory(filename):
    items = []
    try:
        with open(filename, "r") as file:
            for line in file:
                parts = line.split(",")
                
                if len(parts) >= 5:
                    try:
                        origin = parts[4]
                        if "\n" in origin:
                            origin = origin[:origin.index("\n")]
                            
                        item = {
                            "item_name": parts[0],
                            "manufacturer": parts[1],
                            "stock": int(parts[2]),
                            "base_price": float(parts[3]),
                            "origin": origin
                        }
                        items.append(item)
                    except (ValueError, IndexError) as e:
                        print("Error processing line:", line)
                        print("Error details:", e)
    except FileNotFoundError:
        print("Products file not found!")
    
    return items
