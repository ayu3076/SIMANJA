import os
import csv 
import pandas as pd
from tabulate import tabulate 

def df_homepage():
    os.system('cls')
    print('╔════════════════════════════════════════════════════╗')
    print('║  ╔══════════════════════════════════════════════╗  ║')
    print('║  ║     Sistem Manajemen Panen dan Penjualan     ║  ║')
    print('║  ║                                              ║  ║')
    print('║  ║        --------[  SI MANJA  ]-------         ║  ║')
    print('║  ╚══════════════════════════════════════════════╝  ║')
    print('╚════════════════════════════════════════════════════╝')
    print()
    print('----------------------[  MENU  ]----------------------')
    print('[ 1 ]  Login Staf Lapangan')
    print('[ 2 ]  Login Manajer')
    print('[ 3 ]  Registrasi')
    print()
    pilihan = input('Masukkan menu pilihan: ').lower()
    if pilihan == '1' or pilihan == 'login staf lapangan' :
        df_loginstaf()
    elif pilihan == '2' or pilihan == 'login manajer' :
        df_loginmanajer()
    elif pilihan == '3' or pilihan == 'registrasi' :
        df_registrasi()
    else :
        input('Pilihan tidak valid, tekan Enter untuk melanjutkan')
        df_homepage()

def df_user():
    if not os.path.exists('user.csv'):
        with open('user.csv', mode= 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Username','Password','Role'])

def df_registrasi():
    os.system('cls')
    print('╔════════════════════════════════════════╗')
    print('║-------------[  REGISTER  ]-------------║')
    print('╚════════════════════════════════════════╝') 
    df_user()
    with open('user.csv', mode= 'r') as file :
        username_sama = {row['Username'] for row in csv.DictReader(file)}

    role = input('Daftar akun sebagai: ').lower()
    if role == 'staf lapangan' or 'manajer':
        username = input('Daftarkan username anda : ')
        if len(username) < 4 :
            input('Username minimal 4 huruf. Tekan Enter untuk melanjutkan')
            df_registrasi()

        elif username in username_sama :
            print('Username sudah terdaftar!')
            input('Tekan Enter untuk melanjutkan.')
            df_registrasi()

        while True :
            password = input('Masukkan Password: ')
            if len(password) < 8 :
                print('Password minimal 8 karakter.')
                continue

            while True :
                cek = input('Apakah Username dan Password sudah sesuai? (y/t): ').lower()
                if cek == 'y' :
                    with open('user.csv', mode='a', newline='') as file :
                        writer = csv.writer(file)
                        writer.writerow([username, password, role])
                    print('Registrasi berhasil! Silahkan login.')
                    input('Tekan Enter untuk melanjutkan.')
                    df_homepage()
                elif cek == 't' :
                    input('Silahkan tekan Enter untuk melakukan registrasi ulang.')
                    df_homepage()
                else :
                    print('Input tidak valid. Silahkan ulangi.')  
    else :
        input('Input tidak valid. Silahkan tekan Enter untuk coba lagi.')
        df_registrasi()

def df_loginmanajer():
    global usernamelogin
    os.system('cls')
    print('╔════════════════════════════════════════╗')
    print('║------------[ MANAJER LOGIN ]-----------║')
    print('╚════════════════════════════════════════╝')
    df_user()
    username = input('Masukkan Username : ')
    password = input('Masukkan Password : ')

    loginsukses = False
    with open('user.csv', mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row['Username'] == username and row['Password'] == password :
                loginsukses = True
                break
    
    if loginsukses :
        usernamelogin = username
        print('Login berhasil.')
        input('Tekan Enter untuk melanjutkan.')
        os.system('cls')
        df_menumanajer()
    else :
        print('Username atau Password salah.')
        while True:
            cek = input('Apakah anda ingin melanjutkan (y/t) : ').lower()
            if cek == 'y':
                df_loginmanajer()  
            elif cek == 't':
                input('Silahkan tekan Enter untuk kembali ke menu sebelumnya')
                os.system('cls')
                df_homepage() 
            else:
                print('Inputan invalid')

def df_loginstaf():
    global usernamelogin
    os.system('cls')
    print('╔════════════════════════════════════════╗')
    print('║-------------[ STAF LOGIN ]-------------║')
    print('╚════════════════════════════════════════╝')
    df_user()
    username = input('Masukkan Username : ')
    password = input('Masukkan Password : ')

    loginsukses = False
    with open('user.csv', mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row['Username'] == username and row['Password'] == password :
                loginsukses = True
                break

    if loginsukses :
        usernamelogin = username
        print('Login berhasil.')
        input('Tekan Enter untuk melanjutkan.')
        os.system('cls')
        df_menustaf()
    else :
        print('Username atau Password salah.')
        while True:
            cek = input('Apakah anda ingin melanjutkan (y/t) : ').lower()
            if cek == 'y':
                df_loginstaf()  
            elif cek == 't':
                input('Silahkan tekan Enter untuk kembali ke menu sebelumnya')
                os.system('cls')
                df_homepage() 
            else:
                print('Inputan invalid')

def df_menumanajer():
    pass

def df_menustaf():
    pass

df_homepage()