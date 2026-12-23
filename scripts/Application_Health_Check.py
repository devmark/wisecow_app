import requests
import sys
from datetime import datetime

# Application URL
url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:4499"

print("***** Application Health Report *****")
print("Date:", datetime.now())
print("Application URL:", url)

try:
    response = requests.get(
    url,
    timeout=10,
    verify="/home/ubuntu/wisecow-tls/tls.crt"
)

    print("HTTP Status Code:", response.status_code)

    if 200 <= response.status_code < 300:
        print("Application Status: UP")
        sys.exit(0)
    else:
        print("Application Status: DOWN")
        sys.exit(1)

except requests.exceptions.RequestException:
    print("Application Status: DOWN")
    print("Error: Application is not responding correctly")
    sys.exit(1)
