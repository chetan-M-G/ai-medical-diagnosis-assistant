from flask import Flask, render_template, request
from scanner import check_security_headers, scan_ports

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        target_url = request.form.get('url')
        
       
        if not target_url.startswith('http://') and not target_url.startswith('https://'):
            target_url = 'https://' + target_url
            
        
        headers_result = check_security_headers(target_url)
        ports_result = scan_ports(target_url)
        
        
        return render_template(
            'results.html', 
            url=target_url, 
            headers=headers_result, 
            ports=ports_result
        )
        
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
    
