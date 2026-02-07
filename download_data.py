import requests

url = "https://raw.githubusercontent.com/611noorsaeed/Resume-Screening-App/main/UpdatedResumeDataSet.csv"
response = requests.get(url)

if response.status_code == 200:
    with open("UpdatedResumeDataSet.csv", "wb") as f:
        f.write(response.content)
    print("Download successful")
else:
    print(f"Failed to download. Status code: {response.status_code}")
