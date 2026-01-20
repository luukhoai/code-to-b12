import json
import hmac
import hashlib
import datetime
import os
import constants


def get_iso_timestamp():
    """Returns current UTC time in strict ISO 8601 format with 'Z'."""
    now = datetime.datetime.now(datetime.timezone.utc)
    # Remove last 3 digits of microseconds to match the prompt's precision + Z
    return now.strftime(constants.ISO_FORMAT)[:-3] + 'Z'


def canonicalize_json(data):
    """Sorts keys and removes whitespace separators."""
    return json.dumps(data, separators=(',', ':'), sort_keys=True)


def generate_signature(secret, json_payload):
    """Generates HMAC-SHA256 hex digest."""
    secret_bytes = secret.encode('utf-8')
    payload_bytes = json_payload.encode('utf-8')

    return hmac.new(
        secret_bytes,
        payload_bytes,
        hashlib.sha256
    ).hexdigest()


def get_action_run_link():
    """Constructs the GitHub Action run link dynamically."""
    server = os.environ.get('GITHUB_SERVER_URL', 'https://github.com')
    repo = os.environ.get('GITHUB_REPOSITORY', 'unknown/repo')
    run_id = os.environ.get('GITHUB_RUN_ID', '0')
    return f"{server}/{repo}/actions/runs/{run_id}"


def get_repo_link():
    """Constructs the repository link."""
    server = os.environ.get('GITHUB_SERVER_URL', 'https://github.com')
    repo = os.environ.get('GITHUB_REPOSITORY', 'unknown/repo')
    return f"{server}/{repo}"


def get_resume_link():
    """Auto build link RAW for file PDF in repo."""
    server = "https://raw.githubusercontent.com"
    repo = os.environ.get('GITHUB_REPOSITORY', 'unknown/repo')
    branch = "main"
    file_path = "assets/my_resume.pdf"
    return f"{server}/{repo}/{branch}/{file_path}"
