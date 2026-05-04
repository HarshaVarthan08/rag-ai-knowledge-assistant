# app/utils.py
import os

def ensure_dir(directory: str):
    """Ensures that a directory exists, creates it if it doesn't."""
    if not os.path.exists(directory):
        os.makedirs(directory)
