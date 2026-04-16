"""
Entry point to launch the FastAPI application.

Usage:
    python main.py
"""

import uvicorn

if __name__ == "__main__":
    uvicorn.run(
        "src.app:app",        # module:instance
        host="0.0.0.0",
        port=8000,
        reload=False       # pratique en dev
    )