import re

def find_api_keys(text):
    api_key_pattern = r'[a-zA-Z0-9]{32}'
    return re.findall(api_key_pattern, text)

if __name__ == "__main__":
    text = "Here is a sample text with an API key: 1234567890abcdef1234567890abcdef"
    print(find_api_keys(text))
