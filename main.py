import sys
import requests
from constants import B12_URL
import app_secrets
import utils


def main():
    # 1. Gather Data
    details = app_secrets.get_applicant_details()

    payload_data = {
        "name": details["name"],
        "email": details["email"],
        "resume_link": utils.get_resume_link(),
        "repository_link": utils.get_repo_link(),
        "action_run_link": utils.get_action_run_link(),
        "timestamp": utils.get_iso_timestamp()
    }

    # 2. Process Data (Canonicalize)
    json_payload = utils.canonicalize_json(payload_data)

    # 3. Sign Data
    secret = app_secrets.get_signing_secret()
    signature = utils.generate_signature(secret, json_payload)

    # 4. Prepare Headers
    headers = {
        "Content-Type": "application/json",
        "X-Signature-256": f"sha256={signature}"
    }

    # 5. Send Request
    print(f"--- Sending Payload ---\n{json_payload}\n-----------------------")
    print(f"HMAC Signature: {signature}")

    try:
        response = requests.post(
            B12_URL,
            data=json_payload.encode('utf-8'),
            headers=headers
        )

        print(f"Status: {response.status_code}")
        print(f"Response: {response.text}")

        if response.status_code != 200:
            print("Submission failed.")
            sys.exit(1)

        print("Submission successful!")

    except Exception as e:
        print(f"Error during request: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
