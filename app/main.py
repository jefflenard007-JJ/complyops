import os

from fastapi import FastAPI

# Settings come from environment variables, not hard-coded values.
# The same code can then run for any customer.
TENANT = os.getenv("TENANT_NAME", "local")
VERSION = os.getenv("APP_VERSION", "dev")

app = FastAPI(title="ComplyOps", version=VERSION)


@app.get("/health")
def health():
    """Liveness: is the process alive? Deliberately does NOT touch the database."""
    return {"status": "ok", "tenant": TENANT, "version": VERSION}