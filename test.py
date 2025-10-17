import requests

url = "http://127.0.0.1:8000/ready"  # Update path if your endpoint is different

payload = {
    "email": "test@example.com",
    "secret": "supersecret123",  # Make sure this matches STUDENT_SECRET in your .env!
    "task": "captcha-solver-123",
    "round": 1,
    "nonce": "ab12-cdef-3456",
    "brief": "create a captcha solver that handles ?url=https://.../image.png. Default to attached sample.",
    "checks": [
      "Repo has MIT license",
      "README.md is professional"
    ],
    "evaluation_url": "https://example.com/notify",
    "attachments": [
        {
            "name": "sample.png",
            "url": "data:image/png;base64,/9j/4AAQSkZJRgABAQAAAQABAAD..."  # Use actual base64 string
        }
    ]
}

response = requests.post(url, json=payload)
print(response.status_code)
print(response.json())  # or print(response.text)
