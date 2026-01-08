# experiments/assigner.py
import hashlib

def assign_variant(user_id, variants):
    h = hashlib.md5(str(user_id).encode()).hexdigest()
    index = int(h, 16) % len(variants)
    return variants[index]
