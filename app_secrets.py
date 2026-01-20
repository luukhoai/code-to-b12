import os


def get_signing_secret():
    """Retrieves the signing secret from environment variables."""
    secret = os.environ.get("B12_SIGNING_SECRET")
    if not secret:
        raise ValueError(
            "Missing required environment variable: B12_SIGNING_SECRET")
    return secret


def get_applicant_details():
    """Retrieves applicant info from environment variables."""
    # We use .get() with defaults or check for presence
    name = os.environ.get("MY_NAME")
    email = os.environ.get("MY_EMAIL")

    if not all([name, email]):
        raise ValueError(
            "One or more secrets (MY_NAME, MY_EMAIL) are missing.")

    return {
        "name": name,
        "email": email
    }
