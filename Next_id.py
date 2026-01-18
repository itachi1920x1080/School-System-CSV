from file import*
from load import*
def generate_new_id(data_dict):
    if not data_dict:
        return "1"
    # Convert keys to integers to find the max, then convert back to string
    ids = [int(k) for k in data_dict.keys() if k.isdigit()]
    if not ids:
        return "1"
    return str(max(ids) + 1)