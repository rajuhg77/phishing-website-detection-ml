
# URL Feature Extraction

def extract_features(url):
    features = {}

    features["url_length"] = len(url)
    features["has_https"] = 1 if url.startswith("https://") else 0
    features["has_ip"] = 1 if any(char.isdigit() for char in url) else 0

    return features
