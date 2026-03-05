import hashlib
import hmac
import json
import os
import sys
from datetime import datetime, timezone
from urllib.request import Request, urlopen


def main():
    signing_secret = os.environ["SIGNING_SECRET"]
    repository = os.environ["GITHUB_REPOSITORY"]
    run_id = os.environ["GITHUB_RUN_ID"]
    server_url = os.environ.get("GITHUB_SERVER_URL", "https://github.com")

    payload = {
        "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z",
        "name": "Deepanshu Dhruw",
        "email": "dhruwxl@gmail.com",
        "resume_link": "https://drive.google.com/file/d/1VXFrj7qWblfQ0GsHYszBXAKRFxsjs-Cv/view?usp=sharing",
        "repository_link": f"{server_url}/{repository}",
        "action_run_link": f"{server_url}/{repository}/actions/runs/{run_id}",
    }

    body = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")

    signature = hmac.new(
        signing_secret.encode("utf-8"), body, hashlib.sha256
    ).hexdigest()

    req = Request(
        "https://b12.io/apply/submission",
        data=body,
        headers={
            "Content-Type": "application/json",
            "X-Signature-256": f"sha256={signature}",
        },
        method="POST",
    )

    with urlopen(req) as resp:
        result = resp.read().decode("utf-8")
        print(result)

    return 0


if __name__ == "__main__":
    sys.exit(main())
