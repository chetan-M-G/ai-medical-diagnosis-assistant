import requests
import socket
from urllib.parse import urlparse

def check_security_headers(url):
    """Checks for common missing security headers."""
   
    if not url.startswith(('http://', 'https://')):
        url = 'http://' + url
        
    try:
        response = requests.get(url, timeout=5)
        headers = response.headers
        
        security_headers = {
            'Strict-Transport-Security': headers.get('Strict-Transport-Security', 'Missing'),
            'X-Content-Type-Options': headers.get('X-Content-Type-Options', 'Missing'),
            'X-Frame-Options': headers.get('X-Frame-Options', 'Missing'),
            'Content-Security-Policy': headers.get('Content-Security-Policy', 'Missing')
        }
        return security_headers
    except requests.exceptions.RequestException as e:
        return {"Error": f"Could not connect to target: {str(e)}"}

def scan_ports(url):
   def scan_ports(url):
    """Scans common ports to check if they are open."""
    # ... rest of your code ...
    
    
    parsed = urlparse(url)
   
    host = parsed.hostname or parsed.path.split('/')[0]
    
    if not host:
        return {"error": "Invalid URL format. Please enter a valid address."}
        
    common_ports = [80, 443, 21, 22, 8080, 3306]
    open_ports = []
    
    try:
        
        ip = socket.gethostbyname(host)
    except socket.gaierror:
        return {"error": f"Domain '{host}' not found. There might be a DNS issue."}
    
    for port in common_ports:
        
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(0.5)
            result = sock.connect_ex((ip, port))
            if result == 0:
                open_ports.append(port)
        
    return open_ports