import requests

# for i in range(5):
#     response = requests.get("http://127.0.0.1:8000/ask-ai-before")

#     print("Attempt:", i + 1)
#     print("Status:", response.status_code)
#     print("Body:", response.json())
#     print("Student Header:", response.headers.get("X-Student-ID"))
#     print()

for i in range(5):
    response = requests.get("http://127.0.0.1:8000/ask-ai")

    print("Attempt:", i + 1)
    print("Status:", response.status_code)
    print("Body:", response.json())
    print("Student Header:", response.headers.get("X-Student-ID"))
    print()