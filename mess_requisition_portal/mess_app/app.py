from flask import Flask, request, jsonify, render_template, send_file
from flask_cors import CORS
import json, os, csv, io
from datetime import datetime

app = Flask(__name__)
CORS(app)

DATA_FILE = os.path.join(os.path.dirname(__file__), 'data', 'requests.json')
ADMIN_PASSWORD = 'mess2026'

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r') as f:
        try:
            return json.load(f)
        except:
            return []

def save_data(data):
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/submit', methods=['POST'])
def submit():
    req = request.get_json()
    data = load_data()
    req_id = 'REQ-' + datetime.now().strftime('%Y%m%d%H%M%S%f')[:18]
    req['id'] = req_id
    req['status'] = 'Pending'
    req['remarks'] = ''
    req['remarksUpdatedAt'] = None
    req['createdAt'] = datetime.now().isoformat()
    data.append(req)
    save_data(data)
    return jsonify({'success': True, 'id': req_id})

@app.route('/api/track', methods=['GET'])
def track():
    contact = request.args.get('contact', '').strip().lower()
    data = load_data()
    mine = [r for r in data if
            (r.get('phone','').lower() == contact) or
            (r.get('email','').lower() == contact)]
    return jsonify(list(reversed(mine)))

@app.route('/api/admin/login', methods=['POST'])
def admin_login():
    body = request.get_json()
    if body.get('password') == ADMIN_PASSWORD:
        return jsonify({'success': True})
    return jsonify({'success': False}), 401

@app.route('/api/admin/requests', methods=['GET'])
def admin_requests():
    password = request.headers.get('X-Admin-Password','')
    if password != ADMIN_PASSWORD:
        return jsonify({'error': 'Unauthorized'}), 401
    data = load_data()
    status_f = request.args.get('status','')
    cat_f = request.args.get('category','')
    sec_f = request.args.get('section','')
    if status_f:
        data = [r for r in data if r.get('status') == status_f]
    if cat_f:
        data = [r for r in data if r.get('category') == cat_f]
    if sec_f:
        data = [r for r in data if r.get('section') == sec_f]
    return jsonify(list(reversed(data)))

@app.route('/api/admin/update', methods=['POST'])
def admin_update():
    password = request.headers.get('X-Admin-Password','')
    if password != ADMIN_PASSWORD:
        return jsonify({'error': 'Unauthorized'}), 401
    body = request.get_json()
    data = load_data()
    for r in data:
        if r['id'] == body['id']:
            r['status'] = body['status']
            if body.get('remarks') != r.get('remarks'):
                r['remarks'] = body['remarks']
                r['remarksUpdatedAt'] = datetime.now().isoformat()
            break
    save_data(data)
    return jsonify({'success': True})

@app.route('/api/admin/export', methods=['GET'])
def admin_export():
    password = request.headers.get('X-Admin-Password','')
    if password != ADMIN_PASSWORD:
        return jsonify({'error': 'Unauthorized'}), 401
    month = request.args.get('month','')  # format: YYYY-MM
    data = load_data()
    if month:
        data = [r for r in data if r.get('date','').startswith(month)]

    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow([
        'Request ID','Date Submitted','Name','Designation','Phone','Email',
        'Mess Section','Equipment Name','Asset/Stock No.','Category','Status',
        'Remarks','Details'
    ])
    for r in data:
        details = r.get('details', {})
        details_str = ' | '.join(f"{k}: {v}" for k,v in details.items() if v)
        writer.writerow([
            r.get('id',''), r.get('date',''), r.get('name',''),
            r.get('designation',''), r.get('phone',''), r.get('email',''),
            r.get('section',''), r.get('equipName',''), r.get('assetNum',''),
            r.get('category',''), r.get('status',''), r.get('remarks',''),
            details_str
        ])
    output.seek(0)
    filename = f"mess_requests_{month or 'all'}.csv"
    return send_file(
        io.BytesIO(output.getvalue().encode('utf-8-sig')),
        mimetype='text/csv',
        as_attachment=True,
        download_name=filename
    )

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000)
