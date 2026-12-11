from urllib.parse import urlparse  # importing only the function needed from urlib.parse
import ipaddress

url = "https://example.com/login?user=123#details"    #storing the URL in a variable 

result = urlparse(url)
print("Scheme:", result.scheme)
print("Network location:", result.netloc)
print("Hostname:", result.hostname)
print("Port:", result.port)
print("Path:", result.path)
print("Query:", result.query)
print("Fragment:", result.fragment)

urls = [
    "https://login.paypal.com",
    "https://paypal.login-security.com",
    "https://secure.paypal.co.za"
]

for url in urls:
    result = urlparse(url)
    print("URL:", url)
    print("Hostname:", result.hostname)
    print("-" * 40)


hostname = "2001:4860:4860::8888"

try:
    ipaddress.ip_address(hostname)
    print("Warning: URL contains an IP address. ")


except ValueError:
    print("Hostname is not an IP address")