"""Serve the dashboard on this machine.

    python -m quiescent_dashboard.app

The figures come from $QUIESCENT_METRICS, an s3:// address or a local file.
"""

import argparse
import os
import sys
import threading
import webbrowser
from pathlib import Path

import boto3
import uvicorn
from botocore.exceptions import BotoCoreError, ClientError
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, Response
from starlette.middleware.trustedhost import TrustedHostMiddleware

app = FastAPI()
# Another site can point its own name at 127.0.0.1 and read the figures through
# the browser of whoever runs this.
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["127.0.0.1", "localhost"])


@app.get("/")
def page() -> FileResponse:
    return FileResponse(Path(__file__).with_name("dashboard.html"))


@app.get("/api/metrics")
def metrics() -> Response:
    source = os.environ["QUIESCENT_METRICS"]
    try:
        if source.startswith("s3://"):
            bucket, key = source.removeprefix("s3://").split("/", 1)
            file = boto3.client("s3").get_object(Bucket=bucket, Key=key)
            content = file["Body"].read()
        else:
            content = Path(source).read_bytes()
    except (BotoCoreError, ClientError, OSError) as error:
        raise HTTPException(502, f"Could not read {source}. {error}") from error
    return Response(content, media_type="application/json")


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(prog="python -m quiescent_dashboard.app")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args(argv)

    if not os.environ.get("QUIESCENT_METRICS"):
        sys.exit(
            "QUIESCENT_METRICS is not set. Copy .env.example to .env and fill it in,"
            " or run `make demo` for made-up figures."
        )

    url = f"http://127.0.0.1:{args.port}"
    print(f"Dashboard: {url}  (Ctrl+C to stop)")
    if not args.no_browser:
        threading.Timer(1, webbrowser.open, [url]).start()
    uvicorn.run(app, port=args.port, log_level="warning")


if __name__ == "__main__":
    main()
