import os
import uvicorn

def main():
    port = int(os.environ.get("PORT", 8000))

    uvicorn.run(
        "app.api:app",   # مهم جداً: import string
        host="0.0.0.0",
        port=port,
        reload=False     # ممنوع في الإنتاج
    )

if __name__ == "__main__":
    main()
