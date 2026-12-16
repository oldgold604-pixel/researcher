import requests

def check_misconfig(url):
    try:
        response = requests.get(url)
        if response.status_code == 200 and "admin" in response.text.lower():
            return "Potential misconfiguration found!"
        else:
            return "No misconfiguration detected."
    except requests.exceptions.RequestException:
        return "Error accessing the URL."

if __name__ == "__main__":
    url = "http://example.com"
    print(check_misconfig(url))
