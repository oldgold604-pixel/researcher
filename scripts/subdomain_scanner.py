import requests

def find_subdomains(domain):
    subdomains = []
    with open("subdomains.txt", "r") as file:
        for line in file:
            subdomain = line.strip() + "." + domain
            try:
                response = requests.get(f"http://{subdomain}")
                if response.status_code == 200:
                    subdomains.append(subdomain)
            except requests.exceptions.RequestException:
                continue
    return subdomains

if __name__ == "__main__":
    domain = "example.com"
    print(find_subdomains(domain))
