"""Vercel serverless entrypoint.

Vercel's Python runtime runs this file as an ASGI function. The project
modules (app.py, llm.py, tools.py) live in the repo root, so make sure
they are importable, then hand Vercel the FastAPI app.
"""

import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from app import app  # noqa: E402  (FastAPI app served by Vercel)
