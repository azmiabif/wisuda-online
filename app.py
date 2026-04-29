from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Route Home
@app.route('/')
def index():
    return render_template('index.html')

# Route Daftar dengan penanganan POST
@app.route('/daftar', methods=['GET', 'POST'])
def daftar():
    if request.method == 'POST':
        # Mengambil data dari form (untuk sementara belum disimpan ke DB)
        nama = request.form.get('nama')
        nim = request.form.get('nim')
        
        # Simulasi berhasil: Langsung lempar ke dashboard
        print(f"Pendaftar Baru: {nama} ({nim})") # Muncul di terminal VS Code
        return redirect(url_for('dashboard'))
    
    return render_template('daftar.html')

# Route Dashboard
@app.route('/dashboard')
def dashboard():
    # Data dummy (Hardcode)
    data_mahasiswa = [
        {'no': 1, 'nama': 'Budi Santoso', 'nim': '202201001'},
        {'no': 2, 'nama': 'Siti Aminah', 'nim': '202201002'},
        {'no': 3, 'nama': 'Agus Prayogo', 'nim': '202201003'},
        {'no': 4, 'nama': 'Dewi Lestari', 'nim': '202201004'}
    ]
    return render_template('dashboard.html', mahasiswas=data_mahasiswa)

if __name__ == '__main__':
    app.run(debug=True)