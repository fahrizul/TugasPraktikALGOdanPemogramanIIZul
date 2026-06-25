from flask import Flask, render_template, request, redirect, url_for, session
import csv
import os
import re

app = Flask(__name__)
app.secret_key = "mahasiswa123"

USER_FILE = "users.csv"
DATA_FILE = "mahasiswa.csv"

if not os.path.exists(USER_FILE):
    open(USER_FILE, "w").close()

if not os.path.exists(DATA_FILE):
    open(DATA_FILE, "w").close()

class Person:
    def __init__(self, nama):
        self._nama = nama

class Mahasiswa(Person):

    def __init__(self, nim, nama, jurusan):
        super().__init__(nama)
        self.__nim = nim
        self.__jurusan = jurusan

    def tampilkan(self):
        return [
            self.__nim,
            self._nama,
            self.__jurusan
        ]

@app.route('/')
def home():
    return render_template('login.html')


@app.route('/login', methods=['POST'])
def login():

    username = request.form['username']
    password = request.form['password']

    with open(USER_FILE, 'r') as file:

        reader = csv.reader(file)

        for row in reader:

            if len(row) >= 2:

                if row[0] == username and row[1] == password:

                    session['user'] = username
                    return redirect('/dashboard')

    return "Login Gagal"

@app.route('/register')
def register_page():
    return render_template('register.html')


@app.route('/register_save', methods=['POST'])
def register_save():

    username = request.form['username']
    password = request.form['password']

    with open(USER_FILE, 'a', newline='') as file:

        writer = csv.writer(file)

        writer.writerow([
            username,
            password
        ])

    return redirect('/')

@app.route('/dashboard')
def dashboard():

    data = []

    with open(DATA_FILE, 'r') as file:

        reader = csv.reader(file)

        for row in reader:

            if len(row) == 3:
                data.append(row)

    return render_template(
        'dashboard.html',
        data=data
    )

@app.route('/tambah', methods=['POST'])
def tambah():

    try:

        nim = request.form['nim']
        nama = request.form['nama']
        jurusan = request.form['jurusan']

        if not re.match(r'^\d{8}$', nim):
            raise Exception("NIM harus 8 digit")

        mahasiswa = Mahasiswa(
            nim,
            nama,
            jurusan
        )

        with open(DATA_FILE, 'a', newline='') as file:

            writer = csv.writer(file)

            writer.writerow(
                mahasiswa.tampilkan()
            )

    except Exception as e:

        return str(e)

    return redirect('/dashboard')

@app.route('/hapus/<nim>')
def hapus(nim):

    data = []

    with open(DATA_FILE, 'r') as file:
        data = list(csv.reader(file))

    data = [x for x in data if x[0] != nim]

    with open(DATA_FILE, 'w', newline='') as file:
        csv.writer(file).writerows(data)

    return redirect('/dashboard')

@app.route('/cari', methods=['POST'])
def cari():

    target = request.form['nim']

    hasil = []

    with open(DATA_FILE, 'r') as file:

        reader = csv.reader(file)

        for row in reader:

            if row[0] == target:
                hasil.append(row)

    return render_template(
        'dashboard.html',
        data=hasil
    )

@app.route('/bubble')
def bubble():

    with open(DATA_FILE, 'r') as file:
        data = list(csv.reader(file))

    n = len(data)

    for i in range(n):

        for j in range(0, n-i-1):

            if data[j][0] > data[j+1][0]:

                data[j], data[j+1] = \
                data[j+1], data[j]

    with open(DATA_FILE, 'w', newline='') as file:
        csv.writer(file).writerows(data)

    return redirect('/dashboard')

@app.route('/selection')
def selection():

    with open(DATA_FILE, 'r') as file:
        data = list(csv.reader(file))

    n = len(data)

    for i in range(n):

        min_idx = i

        for j in range(i+1, n):

            if data[j][0] < data[min_idx][0]:

                min_idx = j

        data[i], data[min_idx] = \
        data[min_idx], data[i]

    with open(DATA_FILE, 'w', newline='') as file:
        csv.writer(file).writerows(data)

    return redirect('/dashboard')


if __name__ == '__main__':
    print("Flask berhasil dijalankan...")
    app.run(debug=True)