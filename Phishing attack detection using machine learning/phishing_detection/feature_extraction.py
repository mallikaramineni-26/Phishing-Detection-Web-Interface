# Import necessary libraries
from urllib.parse import urlparse
import re

# Function to extract features from a URL for phishing detection
def extract_features(url):
    """
    Extracts beginner-friendly features from a URL.
    Returns a list of features in the order expected by the ML model.
    """
    features = []

    # Feature 1: URL length
    # Longer URLs might be suspicious
    features.append(len(url))

    # Feature 2: Presence of @ symbol
    # @ in URL can be used for phishing to hide the real domain
    features.append(1 if '@' in url else 0)

    # Feature 3: Presence of hyphen in domain
    # Hyphens in domain might indicate fake sites
    parsed = urlparse(url)
    domain = parsed.netloc.split(':')[0]  # Remove port if present
    features.append(1 if '-' in domain else 0)

    # Feature 4: Number of dots in domain
    # More dots could mean subdomains, sometimes used in phishing
    features.append(domain.count('.'))

    # Feature 5: Whether HTTPS is used
    # HTTPS is secure, absence might be suspicious
    features.append(1 if parsed.scheme == 'https' else 0)

    # Feature 6: Whether IP address is used in URL
    # IP addresses instead of domain names are often phishing
    # Check if domain looks like an IP (simple regex for IPv4)
    ip_pattern = r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$'
    features.append(1 if re.match(ip_pattern, domain) else 0)

    # Feature 7: Presence of suspicious words
    # Words like login, verify, etc., are common in phishing URLs
    suspicious_words = ['login', 'verify', 'update', 'bank', 'secure', 'account', 'password', 'signin', 'paypal', 'ebay']
    has_suspicious = any(word in url.lower() for word in suspicious_words)
    features.append(1 if has_suspicious else 0)

    # Feature 8: URL contains digits
    # Some phishing URLs have random digits
    features.append(1 if re.search(r'\d', url) else 0)

    # Feature 9: Domain length
    # Very short or very long domains might be suspicious
    features.append(len(domain))

    # Feature 10: Number of subdomains
    # Too many subdomains can be suspicious
    subdomains = domain.split('.')
    features.append(len(subdomains) - 1 if len(subdomains) > 1 else 0)

    return features

# Example usage (for testing)
if __name__ == "__main__":
    test_url = "https://example-bank-login.com"
    print("Features for", test_url, ":", extract_features(test_url))
