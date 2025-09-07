import requests

url = "http://arxiv.org/pdf/1311.4939v1"

response = requests.get(url)

file_Path = "research_Paper_1.pdf"

if response.status_code == 200:
    with open(file_Path, "wb") as file:
        file.write(response.content)
    print("File downloaded successfully")
else:
    print("Failed to download file")
