from flask import Flask, render_template, request, redirect, url_for
from blockchain import Blockchain

app = Flask(__name__)

# Blockchain setup for Genesis blockchain
blockchain = Blockchain()

# Data storage
donors = []
recipients = []
matches = []

# Home page
@app.route('/')
def index():
    return render_template('index.html', donors=donors, recipients=sorted(recipients, key=lambda r: r['urgency'], reverse=True), matches=matches)

# Donor form page
@app.route('/donor', methods=['GET', 'POST'])
def donor():
    if request.method == 'POST':
        donor = {
            'name': request.form['name'],
            'age': request.form['age'],
            'sex': request.form['sex'],
            'blood_type': request.form['blood_type'],
            'organ': request.form['organ'],
            'address': request.form['address']
        }
        donors.append(donor)
        blockchain.add_transaction(donor)
        return redirect(url_for('index'))
    return render_template('donor_form.html')

# Recipient form page
@app.route('/recipient', methods=['GET', 'POST'])
def recipient():
    if request.method == 'POST':
        recipient = {
            'name': request.form['name'],
            'age': request.form['age'],
            'sex': request.form['sex'],
            'blood_type': request.form['blood_type'],
            'organ': request.form['organ'],
            'address': request.form['address'],
            'urgency': int(request.form['urgency'])
        }
        recipients.append(recipient)
        blockchain.add_transaction(recipient)
        return redirect(url_for('index'))
    return render_template('recipient_form.html')

# Match page
@app.route('/match')
def match():
    global donors, recipients, matches
    for donor in donors[:]:
        for recipient in recipients[:]:
            if donor['organ'] == recipient['organ'] and donor['blood_type'] == recipient['blood_type']:
                matches.append({'donor': donor, 'recipient': recipient})
                donors.remove(donor)
                recipients.remove(recipient)
                blockchain.add_transaction({'match': {'donor': donor, 'recipient': recipient}})
                break
    return render_template('match.html', matches=matches)

if __name__ == '__main__':
    app.run(debug=True)
