from flask import Flask, request
import subprocess
app = Flask(__name__)
@app.route('/fetch_data', methods=['GET'])
def fetch_data():
    target = request.args.get('url')
    out = subprocess.check_output(['curl', target], shell=False)
    return out.decode()
