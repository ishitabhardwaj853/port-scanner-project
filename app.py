from flask import Flask, render_template, request
import socket
from concurrent.futures import ThreadPoolExecutor

app = Flask(__name__)

def scan_ports(target, start, end):
    open_ports = []

    def scan(port):
        try:
            s = socket.socket()
            s.settimeout(1)
            if s.connect_ex((target, port)) == 0:
                open_ports.append(port)
            s.close()
        except:
            pass

    with ThreadPoolExecutor(max_workers=100) as executor:
        executor.map(scan, range(start, end+1))

    return open_ports


@app.route('/', methods=['GET', 'POST'])
def index():
    result = []
    if request.method == 'POST':
        target = request.form['target']
        start = int(request.form['start'])
        end = int(request.form['end'])

        target_ip = socket.gethostbyname(target)
        result = scan_ports(target_ip, start, end)

    return render_template('index.html', result=result)

app.run(debug=True)