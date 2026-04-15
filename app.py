from flask import Flask, render_template, request, send_file, redirect, url_for
import io
from reportlab.pdfgen import canvas

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/auth', methods=['GET', 'POST'])
def auth():
    if request.method == 'POST':
        # Dummy authentication - in real app, check credentials
        return redirect(url_for('dashboard'))
    return render_template('auth.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/generate_pdf', methods=['POST'])
def generate_pdf():
    text = request.form.get('text', 'Hello World')
    buffer = io.BytesIO()
    p = canvas.Canvas(buffer)
    p.drawString(100, 750, text)
    p.showPage()
    p.save()
    buffer.seek(0)
    return send_file(buffer, as_attachment=True, download_name='generated.pdf', mimetype='application/pdf')

if __name__ == '__main__':
    app.run(debug=True)