import psycopg2
from psycopg2 import Error
from tabulate import tabulate
import os
from datetime import date, datetime

# fungsi untuk membersihkan tampilan terminal/console
def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear') # nt untuk windows, clear untuk linux, mac, unix

#fungsi yang  membuat pause/jeda dalam program
def kembali():
    while True:
        inputan_kembali = input('Tekan enter untuk kembali...')
        if inputan_kembali == '':
            clear_terminal()
            break
        else:
            print("Cukup tekan Enter saja!") 

#fungsi yang berfungsi untuk menghubungkan ke database postgreSQL
def connect_db():
    try:
        return psycopg2.connect(
            user="postgres",
            password="Shasa2406?",
            host="localhost",
            port="5432",
            database="SNAKIFY_basda"
        )
    except Exception as e:
        print("Terdapat kesalahan saat menyambungkan koneksi database:", e)
        return None

#fungsi yang menampilkan halaman menu pertama (login / register)
def menu_awal():
    while True:
        clear_terminal()
        print("""
====================================================================================
              
██     ██ ███████ ██       ██████  ██████  ███    ███ ███████     ████████  ██████  
██     ██ ██      ██      ██      ██    ██ ████  ████ ██             ██    ██    ██ 
██  █  ██ █████   ██      ██      ██    ██ ██ ████ ██ █████          ██    ██    ██ 
██ ███ ██ ██      ██      ██      ██    ██ ██  ██  ██ ██             ██    ██    ██ 
 ███ ███  ███████ ███████  ██████  ██████  ██      ██ ███████        ██     ██████  
                                                                                           
              
  █████████  ██████   █████   █████████   █████   ████ █████ ███████████ █████ █████
 ███░░░░░███░░██████ ░░███   ███░░░░░███ ░░███   ███░ ░░███ ░░███░░░░░░█░░███ ░░███ 
░███    ░░░  ░███░███ ░███  ░███    ░███  ░███  ███    ░███  ░███   █ ░  ░░███ ███  
░░█████████  ░███░░███░███  ░███████████  ░███████     ░███  ░███████     ░░█████   
 ░░░░░░░░███ ░███ ░░██████  ░███░░░░░███  ░███░░███    ░███  ░███░░░█      ░░███    
 ███    ░███ ░███  ░░█████  ░███    ░███  ░███ ░░███   ░███  ░███  ░        ░███    
░░█████████  █████  ░░█████ █████   █████ █████ ░░████ █████ █████          █████   
 ░░░░░░░░░  ░░░░░    ░░░░░ ░░░░░   ░░░░░ ░░░░░   ░░░░ ░░░░░ ░░░░░          ░░░░░ 
                 
====================================================================================
1. Login
2. Register
3. Keluar
====================================================================================
""")
        pilihan = input("Pilih menu: ")
        if pilihan == '1':
            hasil = login()
            if hasil[0] is not None:  
                return hasil
        elif pilihan == '2':
            register()   
        elif pilihan == '3':
            logout()
        else:
            print("Pilihan tidak valid!")
            kembali()

#fungsi yang menampilkan daftar menu utama untuk admin sesuai fitur yang tersedia
def menu_admin(id_user):
    clear_terminal()
    # Ambil nama user dari database
    connection = connect_db()
    if connection:
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT nama_user FROM users WHERE id_user = %s", (id_user,))
            user = cursor.fetchone()
            nama_user = user[0] if user else "Admin"
        except:
            nama_user = "Admin"
            cursor.close()
            connection.close()
    else:
        nama_user = "Admin"
    
    while True:
        print(f"""
==============================
    SELAMAT DATANG, {nama_user.upper()}!
==============================

=== MENU ADMIN ===
1. Kelola Produk
2. Lihat Pesanan
3. Ubah Status Pesanan
4. Laporan Keuangan
5. Logout
""")
        pilih = input("Pilih menu: ").strip()
        
        if pilih == "1": 
            kelola_produk()  
        elif pilih == "2": 
            lihat_pesanan()
        elif pilih == "3": 
            ubah_status_pesanan()
        elif pilih == "4":
            laporan()
        elif pilih == "5": 
            logout()
        else:
            print("\nPilihan tidak valid! Silakan pilih 1-5.\n")
            kembali()
        clear_terminal()

def login():
    clear_terminal()
    print("""
==============================
           LOGIN
==============================
""")
    email = input("Masukkan email: ").strip()
    password = input("Masukkan password: ").strip()

    if not email or not password:
        print("\nEmail dan password tidak boleh kosong!")
        kembali()
        return None, None
    
    connection = connect_db()
    if connection:
        cursor = connection.cursor()
        try:
            cursor.execute("SELECT id_user, nama_user, role_user FROM users WHERE email = %s AND password_user = %s", (email, password))
            user = cursor.fetchone()
            
            if user:
                # Return id_user dan role (1 untuk Admin, 2 untuk Pelanggan)
                role_numeric = 1 if user[2] == 'Admin' else 2
                cursor.close()
                connection.close()
                return user[0], role_numeric
            else:
                print("\nEmail atau password salah!")
                kembali()
                cursor.close()
                connection.close()
                return None, None
                
        except Exception as error:
            print(f"\nKesalahan saat login: {error}")
            kembali()
            cursor.close()
            connection.close()
            return None, None

def menu_pembeli(id_user):
    while True:
        clear_terminal() 
        # Ambil nama user dari database
        connection = connect_db()
        if connection:
            cursor = connection.cursor()
            try:
                cursor.execute("SELECT nama_user FROM users WHERE id_user = %s", (id_user,))
                user = cursor.fetchone()
                nama_user = user[0] if user else "Pelanggan"
            except:
                nama_user = "Pelanggan"
            finally:
                cursor.close()
                connection.close()
        else:
            nama_user = "Pelanggan"
        
        print(f"""
======================================
    SELAMAT DATANG, {nama_user.upper()}!
======================================
=== MENU PEMBELI ===
1. Lihat Produk
2. Tambah ke Keranjang
3. Lihat Keranjang
4. Hapus dari Keranjang
5. Checkout
6. Konfirmasi Pesanan
7. Logout
""")  
        pilihan = input("Pilih menu: ").strip()
        
        if pilihan == '1':
            lihat_produk()
        elif pilihan == '2':
            tambah_keranjang(id_user)  
        elif pilihan == '3':
            lihat_keranjang(id_user)   
        elif pilihan == '4':
            hapus_keranjang(id_user)   
        elif pilihan == '5':
            checkout(id_user)          
        elif pilihan == '6':
            konfirmasi_pesanan(id_user)
        elif pilihan == '7':
            logout()
        else:
            print("\nPilihan tidak valid! Silakan pilih 1-7.\n")
            kembali()
        
#fungsi yang dapat membuat dan menyimpan akun untuk pelanggan baru
def register():
    clear_terminal()
    print("""
==============================
         REGISTRASI
==============================
""")  
    connection = connect_db()
    if not connection:
        print("Gagal koneksi ke database!")
        kembali()
        return
    
    cursor = connection.cursor()
    nama = input("Masukkan nama lengkap: ").strip()
    if not nama or len(nama) < 3:
        print("Nama minimal 3 karakter!")
        kembali()
        cursor.close()
        connection.close()
        return
    
    email = input("Masukkan email: ").strip()
    if not email or '@' not in email:
        print("Format email tidak valid!")
        kembali()
        cursor.close()
        connection.close()
        return
    
    try:
        cursor.execute("SELECT email FROM users WHERE email = %s", (email,))
        if cursor.fetchone():
            print("Email sudah terdaftar! Silakan gunakan email lain.")
            kembali()
            cursor.close()
            connection.close()
            return
    except Exception as e:
        print(f"Terjadi kesalahan mengecek email: {e}")
        kembali()
        cursor.close()
        connection.close()
        return
    
    password = input("Masukkan password (maks 15 karakter): ").strip()
    if not password or len(password) < 4:
        print("Password minimal 4 karakter!")
        kembali()
        cursor.close()
        connection.close()
        return
    if len(password) > 15:
        print("Password maksimal 15 karakter!")
        kembali()
        cursor.close()
        connection.close()
        return

    while True:
        password_confirm = input("Konfirmasi password: ").strip()
        if password == password_confirm:
            break
        else:
            print("Password tidak cocok! Silakan coba lagi.")
    
    no_telepon = input("Masukkan nomor telepon (contoh: 081234567890): ").strip()
    if not no_telepon or len(no_telepon) < 10:
        print("Nomor telepon tidak valid!")
        kembali()
        cursor.close()
        connection.close()
        return
    
    try:
        cursor.execute("SELECT no_telepon FROM users WHERE no_telepon = %s", (no_telepon,))
        if cursor.fetchone():
            print("Nomor telepon sudah terdaftar! Silakan gunakan nomor lain.")
            kembali()
            cursor.close()
            connection.close()
            return
    except Exception as e:
        print(f"Terjadi kesalahan mengecek nomor telepon: {e}")
        kembali()
        cursor.close()
        connection.close()
        return
    
    try:
        cursor.execute("INSERT INTO users (nama_user, password_user, email, no_telepon, role_user) VALUES (%s, %s, %s, %s, %s)",
                       (nama, password, email, no_telepon, 'Pelanggan'))
        connection.commit()

        print("\n" + "="*50)
        print("REGISTRASI BERHASIL!")
        print("="*50)
        print(f"Nama: {nama}")
        print(f"Email: {email}")
        print(f"No. Telepon: {no_telepon}")
        print("\nSilakan login dengan akun Anda.")
        print("="*50)
        menu_awal()
        
    except Exception as e:
        connection.rollback()
        print(f"Terjadi kesalahan saat registrasi: {e}")
        kembali()
        
    cursor.close()
    connection.close()

#fungsi yang berfungsi untuk mengelola data produk (tambah, ubah) untuk admin
def kelola_produk():
    clear_terminal()
    
    while True:
        print("""
=== KELOLA PRODUK ===
1. Catat Produksi          
2. Lihat Produk
3. Ubah Status Produk
4. Ubah Harga Produk
0. Kembali
""")
        pilih = input("Pilih menu: ").strip()
        if not pilih:
            print("\nPilihan tidak boleh kosong!\n")
            kembali()
            clear_terminal()
            continue

        if pilih == "1":
            catat_produksi()
            clear_terminal()
        elif pilih == "2":
            lihat_produk()
            kembali()
            clear_terminal()
        elif pilih == "3":
            ubah_status_produk()
            clear_terminal()
        elif pilih == "4":
            ubah_harga_produk()
            clear_terminal()
        elif pilih == "0":
            print("\n✓ Kembali ke menu admin...")
            break
        else:
            print(f"\n Pilihan '{pilih}' tidak valid! Silakan pilih 0-4.\n")
            kembali()
            clear_terminal()

#fungsi yang berfungsi untuk mencatat proses produksi produk dan menyimpannya ke database
def catat_produksi():
    print("\n=== PENCATATAN PRODUKSI ===")
    
    # 1. TANGGAL OTOMATIS (HARI INI)
    tanggal = date.today()
    print(f"Tanggal Produksi: {tanggal}")
    
    connection = connect_db()
    if not connection:
        print("Gagal terhubung ke database!")
        kembali()
        return
    
    cursor = connection.cursor()
    
    try:
        # 2. PILIH VARIAN YANG DIPRODUKSI
        cursor.execute("SELECT id_produk, nama_produk FROM produk ORDER BY id_produk")
        produk_list = cursor.fetchall()
        
        print("\n=== DAFTAR PRODUK ===")
        print(tabulate(produk_list, headers=["ID", "Nama Produk"], tablefmt="grid"))
        print("\n=== PILIH VARIAN YANG DIPRODUKSI ===")
        print("Masukkan ID produk yang akan diproduksi (pisahkan dengan koma jika lebih dari satu)")
        print("Contoh: 1,2,3 atau 1")
        
        # Loop sampai input valid
        while True:
            varian_input = input("ID Produk: ").strip()
            if not varian_input:
                print("ID produk tidak boleh kosong! Silakan coba lagi.\n")
                continue
            
            try:
                varian_ids = [int(x.strip()) for x in varian_input.split(',')]
                valid_ids = [p[0] for p in produk_list]
                varian_ids = [v for v in varian_ids if v in valid_ids]
                
                if not varian_ids:
                    print("Tidak ada varian yang valid! Silakan coba lagi.\n")
                    continue
                
                # Tampilkan varian yang dipilih
                print("\n✓ Varian yang akan diproduksi:")
                varian_dict = {}
                for v_id in varian_ids:
                    produk_nama = next((p[1] for p in produk_list if p[0] == v_id), None)
                    varian_dict[v_id] = produk_nama
                    print(f"  - {produk_nama}")
                break
                
            except ValueError:
                print("Input harus berupa angka! Silakan coba lagi.\n")
        
        # 3. INPUT BAHAN BAKU (SINGKONG, MINYAK, GARAM, BAKING SODA)
        print("\n=== INPUT BAHAN BAKU ===")
        bahan_baku = {}
        
        # A. SINGKONG (kg)
        while True:
            try:
                singkong_kg = float(input("Singkong (kg): "))
                if singkong_kg <= 0:
                    print("Jumlah harus lebih dari 0!\n")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!\n")
        
        while True:
            try:
                biaya_singkong = int(input("Biaya Singkong (Rp): "))
                if biaya_singkong <= 0:
                    print("Biaya tidak boleh kosong!\n")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!\n")
        
        bahan_baku['Singkong'] = {
            'jumlah': singkong_kg,
            'satuan': 'kg',
            'biaya': biaya_singkong
        }
        
        # B. MINYAK GORENG (liter)
        while True:
            try:
                minyak_liter = float(input("Minyak Goreng (liter): "))
                if minyak_liter <= 0:
                    print("Jumlah harus lebih dari 0!\n")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!\n")
        
        while True:
            try:
                biaya_minyak = int(input("Biaya Minyak Goreng (Rp): "))
                if biaya_minyak <= 0:
                    print("Biaya tidak boleh kosong!\n")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!\n")
        
        bahan_baku['Minyak Goreng'] = {
            'jumlah': minyak_liter,
            'satuan': 'liter',
            'biaya': biaya_minyak
        }
        
        # C. GARAM (gram)
        while True:
            try:
                garam_gram = float(input("Garam (gram): "))
                if garam_gram <= 0:
                    print("Jumlah harus lebih dari 0!\n")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!\n")
        
        while True:
            try:
                biaya_garam = int(input("Biaya Garam (Rp): "))
                if biaya_garam < 0:
                    print("Biaya tidak boleh negatif!\n")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!\n")
        
        bahan_baku['Garam'] = {
            'jumlah': garam_gram,
            'satuan': 'gram',
            'biaya': biaya_garam
        }
        
        # D. BAKING SODA (gram)
        while True:
            try:
                baking_soda_gram = float(input("Baking Soda (gram): "))
                if baking_soda_gram <= 0:
                    print("Jumlah harus lebih dari 0!\n")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!\n")
        
        while True:
            try:
                biaya_baking_soda = int(input("Biaya Baking Soda (Rp): "))
                if biaya_baking_soda < 0:
                    print("Biaya tidak boleh negatif!\n")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!\n")
        
        bahan_baku['Baking Soda'] = {
            'jumlah': baking_soda_gram,
            'satuan': 'gram',
            'biaya': biaya_baking_soda
        }
        
        # 4. INPUT BUMBU (SESUAI VARIAN)
        bumbu_dict = {}
        print("\n=== INPUT BUMBU ===")
        
        for v_id in varian_ids:
            nama_varian = varian_dict[v_id].lower()
            
            # Cek apakah perlu bumbu
            if 'original' in nama_varian:
                print(f"✓ {varian_dict[v_id]} - Tidak perlu bumbu (Original)")
                continue
            
            # Tentukan nama bumbu sesuai varian
            if 'balado' in nama_varian:
                nama_bumbu = "Bumbu Balado"
            elif 'jagung' in nama_varian or 'manis' in nama_varian:
                nama_bumbu = "Bumbu Jagung Manis"
            else:
                nama_bumbu = "Bumbu"

            print(f"\n--- {nama_bumbu} untuk {varian_dict[v_id]} ---")
            
            # Input jumlah bumbu
            while True:
                try:
                    jumlah_bumbu = float(input(f"{nama_bumbu} (gram): "))
                    if jumlah_bumbu <= 0:
                        print("Jumlah harus lebih dari 0!\n")
                        continue
                    break
                except ValueError:
                    print("Input harus berupa angka!\n")
            
            # Input biaya bumbu
            while True:
                try:
                    biaya_bumbu = int(input(f"Biaya {nama_bumbu} (Rp): "))
                    if biaya_bumbu < 0:
                        print("Biaya tidak boleh negatif!\n")
                        continue
                    break
                except ValueError:
                    print("Input harus berupa angka!\n")
            
            bumbu_dict[nama_bumbu] = {
                'jumlah': jumlah_bumbu,
                'satuan': 'gram',
                'biaya': biaya_bumbu,
                'untuk_varian': v_id
            }
        
        # 5. INPUT BIAYA TENAGA & OPERASIONAL
        print("\n=== INPUT BIAYA PRODUKSI ===")
        
        while True:
            try:
                biaya_tenaga = int(input("Biaya Tenaga Kerja (Rp): "))
                if biaya_tenaga < 0:
                    print("Biaya tidak boleh negatif!\n")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!\n")
        
        while True:
            try:
                biaya_operasional = int(input("Biaya Operasional (Rp): "))
                if biaya_operasional < 0:
                    print("Biaya tidak boleh negatif!\n")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!\n")
        
        # 6. INPUT HASIL OLAHAN SEBELUM DIBUMBUI
        print("\n=== INPUT HASIL OLAHAN (SEBELUM DIBUMBUI) ===")
        
        while True:
            try:
                total_hasil_olahan_kg = float(input("Total hasil olahan (kg): "))
                if total_hasil_olahan_kg <= 0:
                    print("Jumlah harus lebih dari 0!\n")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!\n")
        
        # 7. HITUNG PEMBAGIAN PER VARIAN
        jumlah_varian = len(varian_ids)
        hasil_per_varian_kg = total_hasil_olahan_kg / jumlah_varian
        hasil_per_varian_gram = hasil_per_varian_kg * 1000
        
        # Hitung jumlah pcs (500 gram per kemasan)
        pcs_per_varian = int(hasil_per_varian_gram / 500)
        sisa_gram = hasil_per_varian_gram % 500
        
        print(f"\nTotal hasil olahan: {total_hasil_olahan_kg} kg")
        print(f"Jumlah varian: {jumlah_varian}")
        print(f"Hasil per varian: {hasil_per_varian_kg} kg ({hasil_per_varian_gram} gram)")
        print(f"Jumlah pcs per varian: {pcs_per_varian} pcs")
        if sisa_gram > 0:
            print(f"Sisa per varian: {sisa_gram} gram")
        
        # 8. SIMPAN KE DATABASE
        print("\n=== MENYIMPAN DATA KE DATABASE ===")
        
        # A. Insert produksi
        cursor.execute("""
            INSERT INTO produksi (tanggal_produksi, biaya_tenaga, biaya_operasional) 
            VALUES (%s, %s, %s) 
            RETURNING id_produksi
        """, (tanggal, biaya_tenaga, biaya_operasional))
        id_produksi = cursor.fetchone()[0]
        connection.commit()
        print(f"✓ ID Produksi: {id_produksi}")
        
        # B. Insert bahan baku
        for nama_bahan, data in bahan_baku.items():
            cursor.execute("""
                INSERT INTO bahan_produksi (nama_bahan, jumlah_bahan, biaya_bahan, id_produksi) 
                VALUES (%s, %s, %s, %s)
            """, (nama_bahan, data['jumlah'], data['biaya'], id_produksi))
        connection.commit()
        print(f"✓ Bahan baku tersimpan ({len(bahan_baku)} jenis)")
        
        # C. Insert bumbu
        if bumbu_dict:
            for nama_bumbu, data in bumbu_dict.items():
                cursor.execute("""
                    INSERT INTO bahan_produksi (nama_bahan, jumlah_bahan, biaya_bahan, id_produksi) 
                    VALUES (%s, %s, %s, %s)
                """, (nama_bumbu, data['jumlah'], data['biaya'], id_produksi))
            connection.commit()
            print(f"✓ Bumbu tersimpan ({len(bumbu_dict)} jenis)")
        
        # D. Insert detail produksi & update stock
        data_produksi = []
        for v_id in varian_ids:
            # Insert detail produksi
            cursor.execute("""
                INSERT INTO detail_produksi (hasil_olahan, id_produksi, id_produk) 
                VALUES (%s, %s, %s)
            """, (hasil_per_varian_kg, id_produksi, v_id))
            
            # Update stock produk
            cursor.execute("""
                UPDATE produk 
                SET stock = stock + %s 
                WHERE id_produk = %s
            """, (pcs_per_varian, v_id))
            
            # Simpan untuk ringkasan
            data_produksi.append([
                varian_dict[v_id],
                f"{hasil_per_varian_kg} kg",
                f"{hasil_per_varian_gram} gram",
                pcs_per_varian,
                f"{sisa_gram} gram" if sisa_gram > 0 else "-"
            ])
        
        connection.commit()
        print(f"✓ Detail produksi tersimpan ({len(varian_ids)} varian)")
        print(f"✓ Stock produk diperbarui")
        
        # 9. TAMPILKAN RINGKASAN
        print("\n" + "="*80)
        print("RINGKASAN PENCATATAN PRODUKSI")
        print("="*80)
        print(f"Tanggal Produksi: {tanggal}")
        print(f"ID Produksi: {id_produksi}")
        
        # Ringkasan Bahan Baku
        print("\n--- BAHAN BAKU ---")
        data_bahan_baku = []
        total_biaya_bahan_baku = 0
        for nama, data in bahan_baku.items():
            data_bahan_baku.append([
                nama, 
                f"{data['jumlah']} {data['satuan']}", 
                f"Rp {data['biaya']:,}"
            ])
            total_biaya_bahan_baku += data['biaya']
        
        print(tabulate(data_bahan_baku, headers=["Bahan", "Jumlah", "Biaya"], tablefmt="grid"))
        print(f"Total Biaya Bahan Baku: Rp {total_biaya_bahan_baku:,}")
        
        # Ringkasan Bumbu
        if bumbu_dict:
            print("\n--- BUMBU ---")
            data_bumbu = []
            total_biaya_bumbu = 0
            for nama, data in bumbu_dict.items():
                varian_nama = varian_dict[data['untuk_varian']]
                data_bumbu.append([
                    nama,
                    f"{data['jumlah']} {data['satuan']}",
                    f"Rp {data['biaya']:,}",
                    varian_nama
                ])
                total_biaya_bumbu += data['biaya']
            
            print(tabulate(data_bumbu, headers=["Bumbu", "Jumlah", "Biaya", "Untuk Varian"], tablefmt="grid"))
            print(f"Total Biaya Bumbu: Rp {total_biaya_bumbu:,}")
        else:
            total_biaya_bumbu = 0
            print("\n--- BUMBU ---")
            print("Tidak ada bumbu (semua varian Original)")
        
        # Ringkasan Biaya Produksi
        print("\n--- BIAYA PRODUKSI ---")
        data_biaya = [
            ["Biaya Tenaga Kerja", f"Rp {biaya_tenaga:,}"],
            ["Biaya Operasional", f"Rp {biaya_operasional:,}"],
            ["Total Biaya Tetap", f"Rp {biaya_tenaga + biaya_operasional:,}"]
        ]
        print(tabulate(data_biaya, headers=["Jenis Biaya", "Jumlah"], tablefmt="grid"))
        
        # Ringkasan Hasil Produksi
        print("\n--- HASIL PRODUKSI ---")
        print(tabulate(data_produksi, 
                      headers=["Varian", "Hasil (kg)", "Hasil (gram)", "Jumlah Pcs", "Sisa"], 
                      tablefmt="grid"))
        
        # Total Biaya Keseluruhan
        total_biaya_keseluruhan = biaya_tenaga + biaya_operasional + total_biaya_bahan_baku + total_biaya_bumbu
        print("\n--- TOTAL BIAYA KESELURUHAN ---")
        print(f"Total Biaya Produksi: Rp {total_biaya_keseluruhan:,}")
        
        print("\n✓ PENCATATAN PRODUKSI BERHASIL!")
        print("="*80)
        
        kembali()
        
    except Exception as e:
        connection.rollback()
        print(f"\nTerjadi kesalahan: {e}")
        print("Semua perubahan dibatalkan.")
        kembali()
        cursor.close()
        connection.close()

#fungsi yang menampilkan seluruh daftar produk yang tersedia beserta informasi lengkapnya
def lihat_produk():
    try:
        connection = connect_db()
        cursor = connection.cursor()
        cursor.execute("SELECT id_produk, nama_produk, stock, harga_jual, status_produk FROM produk ORDER BY id_produk")
        data = cursor.fetchall()

        print("\n========== DAFTAR PRODUK ==========")
        data_formatted = []
        for d in data:
            data_formatted.append([d[0], d[1], d[2], f"Rp {d[3]:,}", d[4]])
        print(tabulate(data_formatted, headers=["ID", "Nama Produk", "Stok", "Harga", "Status"], tablefmt="grid"))
        cursor.close()
        connection.close()
    except Exception as error:
        print(f"Terjadi kesalahan saat menampilkan produk: {error}")   
    kembali() 

#fungsi yang mengubah status produk (aktif/nonaktif)
def ubah_status_produk():
    lihat_produk()
    idp_input = input("\nMasukkan ID produk (pisahkan dengan koma jika lebih dari 1): ").strip()
    
    try:
        if ',' in idp_input:
            id_list = [int(x.strip()) for x in idp_input.split(',')]
        else:
            id_list = [int(idp_input)]
    except ValueError:
        print("ID harus berupa angka!")
        kembali()
        return
    
    print("\n1. Aktif")
    print("2. Stop Produksi")
    status_pilih = input("Pilih status baru (1/2): ")
    
    if status_pilih not in ['1', '2']:
        print("Pilihan tidak valid!")
        kembali()
        return

    status = 'Aktif' if status_pilih == "1" else 'Stop Produksi'

    connection = None
    try:
        connection = connect_db()
        if connection is None:
            print("Gagal terhubung ke database!")
            kembali()
            return
            
        cursor = connection.cursor()

        # Update semua ID yang dipilih
        berhasil = 0
        gagal = 0
        produk_berhasil = []
        produk_gagal = []
        
        for idp in id_list:
            cursor.execute("SELECT nama_produk FROM produk WHERE id_produk = %s", (idp,))
            produk = cursor.fetchone()
            
            if produk:
                cursor.execute("UPDATE produk SET status_produk = %s WHERE id_produk = %s", (status, idp))
                berhasil += 1
                produk_berhasil.append(f"ID {idp}: {produk[0]}")
            else:
                gagal += 1
                produk_gagal.append(f"ID {idp}")
        
        connection.commit()
        
        # Tampilkan ringkasan
        print(f"\n{'='*60}")
        print(f"RINGKASAN PERUBAHAN STATUS")
        print(f"{'='*60}")
        print(f"Status baru: {status}")
        print(f"{'='*60}")
        
        if berhasil > 0:
            print(f"\nBERHASIL ({berhasil} produk):")
            for p in produk_berhasil:
                print(f"  ✓ {p}")
        
        if gagal > 0:
            print(f"\nGAGAL ({gagal} produk):")
            for p in produk_gagal:
                print(f"  ✗ {p} - Tidak ditemukan")
        print(f"\n{'='*60}")
        
        cursor.close()
        connection.close()
        
    except psycopg2.Error as error:
        if connection:
            connection.rollback()
            connection.close()
        print(f"\nDatabase error: {error}")
        kembali() 
        return
        
    except Exception as error:
        if connection:
            connection.close()
        print(f"\nError: {error}")
        kembali()  
        return
    kembali()

#fungsi yang mengubah atau memperbarui harga produk di database sesuai input admin
def ubah_harga_produk():
    clear_terminal()
    print("\n=== UBAH HARGA PRODUK ===")
    
    connection = connect_db()
    if not connection:
        print("Gagal terhubung ke database!")
        kembali()
        return
    
    cursor = connection.cursor()
    try:
        # Tampilkan daftar produk
        cursor.execute("SELECT id_produk, nama_produk, harga_jual, stock FROM produk ORDER BY id_produk")
        data = cursor.fetchall()

        print("\n=== DAFTAR PRODUK ===")
        tabel_produk = []
        for row in data:
            tabel_produk.append([
                row[0],
                row[1],
                f"Rp {row[2]:,}",
                row[3]
            ])
        print(tabulate(tabel_produk, headers=["ID", "Nama Produk", "Harga", "Stock"], tablefmt="grid"))
        
        # Validasi input ID produk
        valid_ids = [row[0] for row in data]
        while True:
            idp_input = input("\nMasukkan ID produk yang ingin diubah harga (atau ketik 0 untuk batal): ").strip()
            if not idp_input:
                print("D produk tidak boleh kosong!\n")
                continue
            
            try:
                idp = int(idp_input)
                if idp == 0:
                    print("\n✓ Perubahan harga dibatalkan.")
                    kembali()
                    return
                if idp not in valid_ids:
                    print(f"ID produk {idp} tidak ditemukan! Silakan coba lagi.\n")
                    continue
                
                break
            except ValueError:
                print("Input harus berupa angka!\n")
        
        # Validasi input harga baru
        while True:
            harga_input = input("Masukkan harga baru: Rp ").strip()
            if not harga_input:
                print("Harga tidak boleh kosong!\n")
                continue
            
            try:
                harga = int(harga_input)
                if harga <= 0:
                    print("Harga harus lebih dari 0!\n")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!\n")
        
        # Update harga
        cursor.execute("UPDATE produk SET harga_jual = %s WHERE id_produk = %s", (harga, idp))
        connection.commit()
        
        if cursor.rowcount > 0:
            # Ambil nama produk
            produk_nama = next((row[1] for row in data if row[0] == idp), "Produk")
            print(f"\nHarga {produk_nama} berhasil diubah menjadi Rp {harga:,}!")
        else:
            print(f"\nGagal mengubah harga produk ID {idp}!")
        
    except Exception as error:
        connection.rollback()
        print(f"\nTerjadi kesalahan: {error}")
        cursor.close()
        connection.close()
    kembali()
#fungsi yang menampilkan seluruh pesanan yang masuk dari pelanggan untuk diproses oleh admin
def lihat_pesanan():
    clear_terminal()
    print("\n=== DAFTAR PESANAN ===")
    connection = connect_db()
    if not connection:
        print("Gagal terhubung ke database!")
        kembali()
        return
    
    cursor = connection.cursor()
    try:
        cursor.execute("""
            SELECT t.id_transaksi, t.tanggal_transaksi, u.nama_user, t.status_transaksi
            FROM transaksi t
            JOIN users u ON u.id_user = t.id_user
            ORDER BY t.id_transaksi
        """)
        data = cursor.fetchall()
        if not data:
            print("\nTidak ada pesanan saat ini.")
        else:
            print(tabulate(data, headers=["ID Transaksi", "Tanggal", "Nama Pembeli", "Status"], tablefmt="grid"))
        
    except Exception as error:
        print(f"\nTerjadi kesalahan saat menampilkan pesanan: {error}")
        cursor.close()
        connection.close()
    kembali() 

#fungsi yang mengubah status pesanan (diproses, dikirim, selesai) memepermudah pelanggan dapat memantau progres
def ubah_status_pesanan():
    clear_terminal()
    print("\n=== UBAH STATUS PESANAN ===")
    connection = connect_db()
    if not connection:
        print("Gagal terhubung ke database!")
        kembali()
        return
    
    cursor = connection.cursor()
    try:
        # Tampilkan daftar pesanan
        cursor.execute("""
            SELECT t.id_transaksi, t.tanggal_transaksi, u.nama_user, t.status_transaksi
            FROM transaksi t
            JOIN users u ON u.id_user = t.id_user
            ORDER BY t.id_transaksi
        """)
        data = cursor.fetchall()
        if not data:
            print("\nTidak ada pesanan saat ini.")
            kembali()
            return
        print("\n=== DAFTAR PESANAN ===")
        print(tabulate(data, headers=["ID Transaksi", "Tanggal", "Nama Pembeli", "Status"], tablefmt="grid"))
        
        # Validasi input ID transaksi
        valid_ids = [row[0] for row in data]
        while True:
            idt_input = input("\nMasukkan ID transaksi yang ingin diubah (atau ketik 0 untuk batal): ").strip()
            if not idt_input:
                print("ID transaksi tidak boleh kosong!\n")
                continue
            
            try:
                idt = int(idt_input)
                if idt == 0:
                    print("\nPerubahan status dibatalkan.")
                    kembali()
                    return
                if idt not in valid_ids:
                    print(f"ID transaksi {idt} tidak ditemukan! Silakan coba lagi.\n")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!\n")
        
        # Tampilkan pilihan status
        print("""
=== PILIH STATUS BARU ===
1. Diproses
2. Dikirim
3. Selesai
""")
        # Validasi input pilihan status
        while True:
            pilih = input("Pilih status (1/2/3): ").strip()
            if not pilih:
                print("Pilihan tidak boleh kosong!\n")
                continue
            if pilih in ['1', '2', '3']:
                break
            else:
                print("Pilihan tidak valid! Masukkan 1, 2, atau 3.\n")
        
        # Tentukan status berdasarkan pilihan
        status_map = {
            '1': 'Diproses',
            '2': 'Dikirim',
            '3': 'Selesai'
        }
        status = status_map[pilih]
        
        # Update status
        cursor.execute("""
            UPDATE transaksi 
            SET status_transaksi = %s 
            WHERE id_transaksi = %s
        """, (status, idt))
        connection.commit()
        
        if cursor.rowcount > 0:
            print(f"\n Status pesanan ID {idt} berhasil diubah menjadi '{status}'!")
        else:
            print(f"\n Gagal mengubah status pesanan ID {idt}!")
        
    except Exception as error:
        connection.rollback()
        print(f"\nTerjadi kesalahan: {error}")
        cursor.close()
        connection.close()
    kembali()

#fungsi yang menambahkan produk ke dalam keranjang belanja pelanggan
def tambah_keranjang(id_user):
    lihat_produk()
    
    connection = None
    try:
        # Validasi input ID produk
        while True:
            try:
                idp = int(input("\nMasukkan ID produk: "))
                
                # Validasi ID produk (hanya boleh 1, 2, atau 3)
                if idp not in [1, 2, 3]:
                    print("ID produk tidak valid! Hanya tersedia ID 1, 2, atau 3.")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka (1, 2, atau 3)!")
        
        # Validasi input jumlah
        while True:
            try:
                qty = int(input("Jumlah: "))
                if qty <= 0:
                    print("Jumlah harus lebih dari 0!")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!")
        
        connection = connect_db()
        if not connection:
            print("Gagal terhubung ke database!")
            kembali()
            return
        
        cursor = connection.cursor()
        
        # Cek apakah produk ada dan ambil harganya
        cursor.execute("SELECT nama_produk, harga_jual, stock FROM produk WHERE id_produk = %s", (idp,))
        produk = cursor.fetchone()
        
        if not produk:
            print(f"Produk dengan ID {idp} tidak ditemukan!")
            cursor.close()
            connection.close()
            kembali()
            return
        
        nama_produk, harga, stock = produk
        
        # Cek stock
        if qty > stock:
            print(f"Stock tidak cukup! Tersedia: {stock}, Diminta: {qty}")
            cursor.close()
            connection.close()
            kembali()
            return
        
        # Cek apakah user sudah punya keranjang
        cursor.execute("""
            SELECT id_keranjang 
            FROM users 
            WHERE id_user = %s
        """, (id_user,))
        
        user_result = cursor.fetchone()
        
        if user_result and user_result[0] is not None:
            # User sudah punya keranjang
            id_keranjang = user_result[0]
        else:
            # Buat keranjang baru
            cursor.execute("""
                INSERT INTO keranjang (tanggal_dibuat, tanggal_diupdate) 
                VALUES (%s, %s) 
                RETURNING id_keranjang
            """, (date.today(), date.today()))
            id_keranjang = cursor.fetchone()[0]
            
            # Update user dengan id_keranjang yang baru
            cursor.execute("""
                UPDATE users 
                SET id_keranjang = %s 
                WHERE id_user = %s
            """, (id_keranjang, id_user))
            connection.commit()
        
        # Cek apakah produk sudah ada di keranjang
        cursor.execute("""
            SELECT id_detail_keranjang, kuantitas 
            FROM detail_keranjang 
            WHERE id_keranjang = %s AND id_produk = %s
        """, (id_keranjang, idp))
        
        detail_result = cursor.fetchone()
        
        if detail_result:
            # Update jumlah produk yang sudah ada
            id_detail, qty_lama = detail_result
            qty_baru = qty_lama + qty
            
            cursor.execute("""
                UPDATE detail_keranjang 
                SET kuantitas = %s, harga = %s 
                WHERE id_detail_keranjang = %s
            """, (qty_baru, harga, id_detail))
            
            # Update tanggal_diupdate di keranjang
            cursor.execute("""
                UPDATE keranjang 
                SET tanggal_diupdate = %s 
                WHERE id_keranjang = %s
            """, (date.today(), id_keranjang))
            
            connection.commit()
            print(f"\n✓ Jumlah produk '{nama_produk}' diperbarui!")
            print(f"  Jumlah sebelumnya: {qty_lama}")
            print(f"  Ditambah: {qty}")
            print(f"  Total sekarang: {qty_baru}")
        else:
            # Tambah produk baru ke keranjang
            cursor.execute("""
                INSERT INTO detail_keranjang (kuantitas, harga, id_produk, id_keranjang) 
                VALUES (%s, %s, %s, %s)
            """, (qty, harga, idp, id_keranjang))
            
            # Update tanggal_diupdate di keranjang
            cursor.execute("""
                UPDATE keranjang 
                SET tanggal_diupdate = %s 
                WHERE id_keranjang = %s
            """, (date.today(), id_keranjang))
            
            connection.commit()
            print(f"\n✓ Produk '{nama_produk}' berhasil ditambahkan ke keranjang!")
            print(f"  Jumlah: {qty} pcs")
            print(f"  Harga satuan: Rp {harga:,}")
        
        # Hitung total item di keranjang
        cursor.execute("""
            SELECT COUNT(*) 
            FROM detail_keranjang 
            WHERE id_keranjang = %s
        """, (id_keranjang,))
        total_items = cursor.fetchone()[0]
        print(f"\n✓ Total jenis produk di keranjang: {total_items}")
        cursor.close()
        connection.close()
        
    except Exception as e:
        if connection:
            connection.rollback()
            connection.close()
        print(f"\nTerjadi kesalahan: {e}")
    kembali()

#fungsi yang menampilkan isi keranjang belanja beserta total harga dan jumlah barang
def lihat_keranjang(id_user):
    print("\n=== KERANJANG BELANJA ===")
    
    try:
        connection = connect_db()
        if not connection:
            print("Gagal terhubung ke database!")
            kembali()
            return
        
        cursor = connection.cursor()
        # Cek apakah user punya keranjang (ambil dari tabel users)
        cursor.execute("""
            SELECT id_keranjang 
            FROM users 
            WHERE id_user = %s
        """, (id_user,))
        
        user_result = cursor.fetchone()
        
        # Jika user tidak punya keranjang atau id_keranjang NULL
        if not user_result or user_result[0] is None:
            print("\n" + "="*60)
            print("Keranjang Anda masih kosong!")
            print("Silakan tambahkan produk terlebih dahulu.")
            print("="*60)
            cursor.close()
            connection.close()
            kembali()
            return
        
        id_keranjang = user_result[0]
        
        # Ambil detail keranjang
        cursor.execute("""
            SELECT tanggal_dibuat, tanggal_diupdate 
            FROM keranjang 
            WHERE id_keranjang = %s
        """, (id_keranjang,))
        
        keranjang_result = cursor.fetchone()
        
        if not keranjang_result:
            print("\n" + "="*60)
            print("Keranjang Anda masih kosong!")
            print("="*60)
            cursor.close()
            connection.close()
            kembali()
            return
        
        tgl_dibuat, tgl_update = keranjang_result
        
        # Ambil detail keranjang dengan join ke produk
        cursor.execute("""
            SELECT 
                dk.id_detail_keranjang,
                p.nama_produk, 
                dk.kuantitas, 
                dk.harga,
                (dk.kuantitas * dk.harga) as subtotal
            FROM detail_keranjang dk
            JOIN produk p ON dk.id_produk = p.id_produk
            WHERE dk.id_keranjang = %s
            ORDER BY dk.id_detail_keranjang
        """, (id_keranjang,))
        
        items = cursor.fetchall()
        
        if not items:
            print("\n" + "="*60)
            print("Keranjang Anda masih kosong!")
            print("Silakan tambahkan produk terlebih dahulu.")
            print("="*60)
            cursor.close()
            connection.close()
            kembali()
            return
        
        # Tampilkan dalam tabel
        data_keranjang = []
        total = 0
        
        for i, (id_detail, nama, qty, harga, subtotal) in enumerate(items, start=1):
            data_keranjang.append([
                i, 
                nama, 
                qty, 
                f"Rp {harga:,}", 
                f"Rp {subtotal:,}"
            ])
            total += subtotal
        
        print(tabulate(data_keranjang, 
                      headers=["No", "Produk", "Jumlah", "Harga", "Subtotal"], 
                      tablefmt="grid"))
        
        print(f"\n{'='*60}")
        print(f"Total: Rp {total:,}")
        print(f"Jumlah jenis produk: {len(items)}")
        print(f"Dibuat: {tgl_dibuat}")
        print(f"Terakhir diupdate: {tgl_update}")
        print(f"{'='*60}")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")
    
    kembali()

#fungsi yang menghapus produk dari keranjang belanja pelanggan
def hapus_keranjang(id_user):
    print("\n=== HAPUS DARI KERANJANG ===")
    
    connection = None
    try:
        connection = connect_db()
        if not connection:
            print("Gagal terhubung ke database!")
            kembali()
            return
        
        cursor = connection.cursor()
        
        # Cek apakah user punya keranjang
        cursor.execute("""
            SELECT id_keranjang 
            FROM users 
            WHERE id_user = %s
        """, (id_user,))
        
        user_result = cursor.fetchone()
        
        if not user_result or user_result[0] is None:
            print("\n" + "="*60)
            print("Keranjang Anda masih kosong!")
            print("Silakan tambahkan produk terlebih dahulu.")
            print("="*60)
            cursor.close()
            connection.close()
            kembali()
            return
        
        id_keranjang = user_result[0]
        
        # Ambil detail keranjang
        cursor.execute("""
            SELECT 
                dk.id_detail_keranjang,
                p.nama_produk, 
                dk.kuantitas, 
                dk.harga,
                dk.id_produk
            FROM detail_keranjang dk
            JOIN produk p ON dk.id_produk = p.id_produk
            WHERE dk.id_keranjang = %s
            ORDER BY dk.id_detail_keranjang
        """, (id_keranjang,))
        
        items = cursor.fetchall()
        
        if not items:
            print("\n" + "="*60)
            print("Keranjang Anda masih kosong!")
            print("Silakan tambahkan produk terlebih dahulu.")
            print("="*60)
            cursor.close()
            connection.close()
            kembali()
            return
        
        # Tampilkan keranjang
        print("\n--- ISI KERANJANG ---")
        data_keranjang = []
        for i, (id_detail, nama, qty, harga, id_produk) in enumerate(items, start=1):
            data_keranjang.append([
                i, 
                nama, 
                qty, 
                f"Rp {harga:,}"
            ])
        
        print(tabulate(data_keranjang, 
                      headers=["No", "Produk", "Jumlah", "Harga Satuan"], 
                      tablefmt="grid"))
        
        # Input nomor item yang mau dihapus
        while True:
            try:
                idx = int(input("\nMasukkan nomor item yang ingin dikurangi/dihapus: "))
                if idx < 1 or idx > len(items):
                    print(f"Nomor item tidak valid! Pilih 1-{len(items)}")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!")
        
        id_detail, nama_produk, qty_sekarang, harga, id_produk = items[idx - 1]
        
        print(f"\n--- {nama_produk} ---")
        print(f"Jumlah saat ini: {qty_sekarang} pcs")
        
        # Input jumlah yang mau dihapus
        while True:
            try:
                hapus_qty = int(input("Masukkan jumlah yang ingin dihapus (0 untuk batal): "))
                if hapus_qty < 0:
                    print("Jumlah tidak boleh negatif!")
                    continue
                if hapus_qty == 0:
                    print("\n✓ Penghapusan dibatalkan")
                    cursor.close()
                    connection.close()
                    kembali()
                    return
                if hapus_qty > qty_sekarang:
                    print(f"Jumlah melebihi yang ada di keranjang! (Maksimal: {qty_sekarang})")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!")
        
        if hapus_qty >= qty_sekarang:
            # Hapus item dari keranjang
            cursor.execute("""
                DELETE FROM detail_keranjang 
                WHERE id_detail_keranjang = %s
            """, (id_detail,))
            
            print(f"\n✓ '{nama_produk}' berhasil dihapus dari keranjang!")
        else:
            # Kurangi jumlah item
            qty_baru = qty_sekarang - hapus_qty
            cursor.execute("""
                UPDATE detail_keranjang 
                SET kuantitas = %s 
                WHERE id_detail_keranjang = %s
            """, (qty_baru, id_detail))
            
            print(f"\n✓ Jumlah '{nama_produk}' berhasil dikurangi!")
            print(f"  Jumlah sebelumnya: {qty_sekarang}")
            print(f"  Dikurangi: {hapus_qty}")
            print(f"  Sisa sekarang: {qty_baru}")
        
        # Update tanggal_diupdate
        cursor.execute("""
            UPDATE keranjang 
            SET tanggal_diupdate = %s 
            WHERE id_keranjang = %s
        """, (date.today(), id_keranjang))
        
        connection.commit()
        
        # Cek apakah keranjang masih ada isinya
        cursor.execute("""
            SELECT COUNT(*) 
            FROM detail_keranjang 
            WHERE id_keranjang = %s
        """, (id_keranjang,))
        
        sisa_items = cursor.fetchone()[0]
        
        if sisa_items == 0:
            # Hapus keranjang dan set NULL di users
            cursor.execute("""
                UPDATE users 
                SET id_keranjang = NULL 
                WHERE id_user = %s
            """, (id_user,))
            
            cursor.execute("""
                DELETE FROM keranjang 
                WHERE id_keranjang = %s
            """, (id_keranjang,))
            
            connection.commit()
            print("\n✓ Keranjang sekarang kosong dan telah dihapus")
        else:
            print(f"\n✓ Sisa jenis produk di keranjang: {sisa_items}")
        
        cursor.close()
        connection.close()
        
    except Exception as e:
        if connection:
            connection.rollback()
            connection.close()
        print(f"Terjadi kesalahan: {e}")
    
    kembali()

#fungsi yang memproses pembayaran dan membuat transaksi baru berdasarkan isi keranjang
def checkout(id_user):
    print("\n=== CHECKOUT ===")
    
    connection = None
    try:
        connection = connect_db()
        if not connection:
            print("Gagal terhubung ke database!")
            kembali()
            return
        
        cursor = connection.cursor()
        
        # Cek apakah user punya keranjang
        cursor.execute("""
            SELECT id_keranjang 
            FROM users 
            WHERE id_user = %s
        """, (id_user,))
        
        user_result = cursor.fetchone()
        
        if not user_result or user_result[0] is None:
            print("\n" + "="*60)
            print("Keranjang Anda masih kosong!")
            print("Silakan tambahkan produk terlebih dahulu.")
            print("="*60)
            cursor.close()
            connection.close()
            kembali()
            return
        
        id_keranjang = user_result[0]
        
        # AMBIL DATA ITEMS DARI KERANJANG
        cursor.execute("""
    SELECT 
        dk.id_detail_keranjang,
        dk.id_produk,
        p.nama_produk,
        dk.kuantitas,
        dk.harga,  
        p.stock,
        (dk.kuantitas * dk.harga) as subtotal  
    FROM detail_keranjang dk
    JOIN produk p ON dk.id_produk = p.id_produk
    WHERE dk.id_keranjang = %s
""", (id_keranjang,))
        
        items = cursor.fetchall()
        
        # Cek apakah ada items di keranjang
        if not items:
            print("\n" + "="*60)
            print("Keranjang Anda masih kosong!")
            print("Silakan tambahkan produk terlebih dahulu.")
            print("="*60)
            cursor.close()
            connection.close()
            kembali()
            return
        
        # Tampilkan keranjang
        print("\n--- RINGKASAN PESANAN ---")
        data_keranjang = []
        total = 0
        
        for id_detail, id_produk, nama, qty, harga, stock, subtotal in items:
            data_keranjang.append([
                nama, 
                qty, 
                f"Rp {harga:,}", 
                f"Rp {subtotal:,}"
            ])
            total += subtotal
        
        print(tabulate(data_keranjang, 
                      headers=["Produk", "Jumlah", "Harga", "Subtotal"], 
                      tablefmt="grid"))
        print(f"\nTotal Pembayaran: Rp {total:,}")
        
        # Konfirmasi lanjut checkout
        print("\n" + "="*60)
        konfirmasi_checkout = input("Lanjut ke checkout? (y/n): ")
        if konfirmasi_checkout.lower() != 'y':
            print("Checkout dibatalkan")
            cursor.close()
            connection.close()
            kembali()
            return
        
        # INPUT ALAMAT PENGIRIMAN
        print("\n=== INPUT ALAMAT PENGIRIMAN ===")
        
        while True:
            kab = input("Kabupaten: ").strip().title()
            if kab:
                break
            print("Kabupaten tidak boleh kosong!")
        
        while True:
            kec = input("Kecamatan: ").strip().title()
            if kec:
                break
            print("Kecamatan tidak boleh kosong!")
        
        while True:
            desa = input("Desa: ").strip().title()
            if desa:
                break
            print("Desa tidak boleh kosong!")
        
        while True:
            jalan = input("Nama Jalan: ").strip().title()
            if jalan:
                break
            print("Nama jalan tidak boleh kosong!")
        
        # Konfirmasi alamat
        alamat_lengkap = f"Jalan {jalan}, Desa {desa}, Kecamatan {kec}, Kabupaten {kab}"
        print("\n=== KONFIRMASI ALAMAT ===")
        print(f"Alamat: {alamat_lengkap}")
        konfirmasi_alamat = input("Apakah alamat sudah benar? (y/n): ")
        if konfirmasi_alamat.lower() != "y":
            print("\nCheckout dibatalkan. Silakan input ulang alamat.")
            cursor.close()
            connection.close()
            kembali()
            return
        
        # METODE PEMBAYARAN
        print("\n=== METODE PEMBAYARAN ===")
        print("1. Transfer Bank")
        print("2. QRIS")
        print("3. Cash")
        
        metode_map = {"1": "Transfer Bank", "2": "QRIS", "3": "Cash"}
        while True:
            pilih = input("Pilih metode pembayaran (1/2/3): ")
            if pilih in metode_map:
                metode = metode_map[pilih]
                break
            print("Pilihan tidak valid! Pilih 1, 2, atau 3")
        
        # 1. Simpan alamat
        # Kabupaten
        cursor.execute("SELECT id_kabupaten FROM kabupaten WHERE nama_kabupaten = %s", (kab,))
        res_kab = cursor.fetchone()
        if res_kab:
            id_kab = res_kab[0]
        else:
            cursor.execute("INSERT INTO kabupaten (nama_kabupaten) VALUES (%s) RETURNING id_kabupaten", (kab,))
            id_kab = cursor.fetchone()[0]
        
        # Kecamatan
        cursor.execute("""
            SELECT id_kecamatan 
            FROM kecamatan 
            WHERE nama_kecamatan = %s AND id_kabupaten = %s
        """, (kec, id_kab))
        res_kec = cursor.fetchone()
        if res_kec:
            id_kec = res_kec[0]
        else:
            cursor.execute("""
                INSERT INTO kecamatan (nama_kecamatan, id_kabupaten)
                VALUES (%s, %s) RETURNING id_kecamatan
            """, (kec, id_kab))
            id_kec = cursor.fetchone()[0]
        
        # Desa
        cursor.execute("""
            SELECT id_desa 
            FROM desa 
            WHERE nama_desa = %s AND id_kecamatan = %s
        """, (desa, id_kec))
        res_desa = cursor.fetchone()
        if res_desa:
            id_desa = res_desa[0]
        else:
            cursor.execute("""
                INSERT INTO desa (nama_desa, id_kecamatan)
                VALUES (%s, %s) RETURNING id_desa
            """, (desa, id_kec))
            id_desa = cursor.fetchone()[0]
        
        # Jalan (DIPERBAIKI: Hapus id_user karena kolom tidak ada)
        cursor.execute("""
            INSERT INTO jalan (nama_jalan, id_desa)
            VALUES (%s, %s) RETURNING id_jalan
        """, (jalan, id_desa))
        id_jalan = cursor.fetchone()[0]
        
        # 2. Insert transaksi (DIPERBAIKI: Tambahkan id_jalan)
        cursor.execute("""
            INSERT INTO transaksi (tanggal_transaksi, status_transaksi, id_user, id_jalan)
            VALUES (%s, %s, %s, %s) RETURNING id_transaksi
        """, (date.today(), "Diproses", id_user, id_jalan))
        id_trans = cursor.fetchone()[0]
        
        # 3. Insert detail transaksi & update stock
        gagal_items = []
        berhasil_items = []
        
        for id_detail, id_produk, nama_produk, qty, harga, stock, subtotal in items:
            # Cek stock terkini
            if qty > stock:
                gagal_items.append(f"{nama_produk} - Stok kurang (tersisa {stock}, diminta {qty})")
                continue
            
            # Insert detail transaksi
            cursor.execute("""
                INSERT INTO detail_transaksi (kuantitas, subtotal, id_produk, id_transaksi)
                VALUES (%s, %s, %s, %s)
            """, (qty, subtotal, id_produk, id_trans))
            
            # Update stock produk
            cursor.execute("""
                UPDATE produk 
                SET stock = stock - %s 
                WHERE id_produk = %s
            """, (qty, id_produk))
            
            berhasil_items.append(f"{nama_produk} x {qty}")
        
        # 4. Insert metode pembayaran
        cursor.execute("""
            INSERT INTO metode_pembayaran (jenis_pembayaran, id_transaksi)
            VALUES (%s, %s)
        """, (metode, id_trans))
        
        # 5. Hapus keranjang setelah checkout berhasil
        cursor.execute("""
            DELETE FROM detail_keranjang 
            WHERE id_keranjang = %s
        """, (id_keranjang,))
        
        # Set id_keranjang user jadi NULL
        cursor.execute("""
            UPDATE users 
            SET id_keranjang = NULL 
            WHERE id_user = %s
        """, (id_user,))
        
        cursor.execute("""
            DELETE FROM keranjang 
            WHERE id_keranjang = %s
        """, (id_keranjang,))
        connection.commit()
        
        # TAMPILKAN RINGKASAN
        print("\n" + "="*70)
        print("CHECKOUT BERHASIL!")
        print("="*70)
        print(f"ID Transaksi      : {id_trans}")
        print(f"Tanggal           : {date.today()}")
        print(f"Alamat Pengiriman : {alamat_lengkap}")
        print(f"Metode Pembayaran : {metode}")
        print(f"Status            : Diproses")
        print(f"Total Pembayaran  : Rp {total:,}")
        if berhasil_items:
            print("\nProduk berhasil dipesan:")
            for item in berhasil_items:
                print(f"  ✓ {item}")
        if gagal_items:
            print("\nProduk gagal dipesan:")
            for item in gagal_items:
                print(f"  ✗ {item}")
        
        print("\nTerima kasih telah berbelanja di Snakify!")
        print("="*70)
        cursor.close()
        connection.close()
        
    except Exception as e:
        if connection:
            connection.rollback()
            connection.close()
        print(f"\nTerjadi kesalahan: {e}")
    kembali()


#fungsi yang digunakan admin untuk mengkonfirmasi pesanan yang telah dilakukan pelanggan
def konfirmasi_pesanan(id_user):
    connection = connect_db()
    if connection == None:
        print("Gagal terhubung ke database!")
        return
    
    cursor = connection.cursor()
    try:
        query = """
            SELECT t.id_transaksi, t.tanggal_transaksi, t.status_transaksi 
            FROM transaksi t
            WHERE t.id_user = %s AND t.status_transaksi = 'Dikirim'
        """
        cursor.execute(query, (id_user,))
        pesanan = cursor.fetchall()
        if len(pesanan) == 0:
            print("\nTidak ada pesanan yang perlu dikonfirmasi.")
            cursor.close()
            connection.close()
            kembali()
            return
        
        print("\n=== PESANAN YANG SUDAH DIKIRIM ===")
        print(tabulate(pesanan, headers=["ID Transaksi", "Tanggal", "Status"], tablefmt="grid"))
        print("\nApakah produk telah diterima?")
        konfirmasi = input("Jawab (Ya/Tidak): ")
        if konfirmasi.lower() == 'ya':
            query_update = """
                UPDATE transaksi 
                SET status_transaksi = 'Selesai' 
                WHERE id_user = %s AND status_transaksi = 'Dikirim'
            """
            cursor.execute(query_update, (id_user,))
            connection.commit()
            print("\n✓ Pesanan berhasil dikonfirmasi!")
            print("Status transaksi telah diperbarui menjadi 'Selesai'")
        else:
            print("\nKonfirmasi dibatalkan.")
        kembali()
    
    except Exception as e:
        connection.rollback()
        print(f"\nTerjadi kesalahan saat konfirmasi pesanan: {e}")
        kembali()
    
    cursor.close()
    connection.close()

#fungsi yang menampilkan laporan transaksi / penjualan untuk keperluan monitoring admin
def laporan():
    clear_terminal()
    print("\n=== LAPORAN KEUANGAN ===")
    print("1. Laporan Bulanan")
    print("2. Laporan Tahunan")
    
    # Validasi pilihan laporan
    while True:
        pilihan = input("Pilih jenis laporan (1/2): ").strip()
        if not pilihan:
            print("Pilihan tidak boleh kosong!\n")
            continue
        if pilihan in ['1', '2']:
            break
        else:
            print("Pilihan tidak valid! Masukkan 1 atau 2.\n")
    
    # Validasi input tahun
    while True:
        try:
            tahun_input = input("Masukkan tahun: ").strip()
            if not tahun_input:
                print("Tahun tidak boleh kosong!\n")
                continue
            tahun = int(tahun_input)
            if tahun < 1900 or tahun > 2100:
                print("Tahun tidak valid! Masukkan tahun antara 1900-2100.\n")
                continue
            break
        except ValueError:
            print("Input harus berupa angka!\n")

    if pilihan == '1':
        # Validasi input bulan
        while True:
            try:
                bulan_input = input("Masukkan bulan (1-12): ").strip()
                if not bulan_input:
                    print("Bulan tidak boleh kosong!\n")
                    continue
                bulan = int(bulan_input)
                if bulan < 1 or bulan > 12:
                    print("Bulan harus antara 1-12!\n")
                    continue
                break
            except ValueError:
                print("Input harus berupa angka!\n")
        
        tanggal_awal = date(tahun, bulan, 1)
        if bulan == 12:
            tanggal_akhir = date(tahun + 1, 1, 1)
        else:
            tanggal_akhir = date(tahun, bulan + 1, 1)
    else:
        tanggal_awal = date(tahun, 1, 1)
        tanggal_akhir = date(tahun + 1, 1, 1)

    connection = connect_db()
    if connection is None:
        print("Gagal terhubung ke database")
        kembali()
        return

    cursor = connection.cursor()
    try:
        # Query 1: Total Produksi
        query1 = """
            SELECT SUM(hasil_olahan)
            FROM detail_produksi dp
            JOIN produksi p ON dp.id_produksi = p.id_produksi
            WHERE p.tanggal_produksi >= %s AND p.tanggal_produksi < %s
        """
        cursor.execute(query1, (tanggal_awal, tanggal_akhir))
        hasil = cursor.fetchone()
        total_produksi = hasil[0] if hasil[0] != None else 0

        # Query 2: Total Penjualan
        query2 = """
            SELECT SUM(dt.kuantitas)
            FROM detail_transaksi dt
            JOIN transaksi t ON dt.id_transaksi = t.id_transaksi
            WHERE t.tanggal_transaksi >= %s AND t.tanggal_transaksi < %s
        """
        cursor.execute(query2, (tanggal_awal, tanggal_akhir))
        hasil = cursor.fetchone()
        total_penjualan = hasil[0] if hasil[0] != None else 0

        # Query 3: Total Pendapatan
        query3 = """
            SELECT SUM(dt.subtotal)
            FROM detail_transaksi dt
            JOIN transaksi t ON dt.id_transaksi = t.id_transaksi
            WHERE t.tanggal_transaksi >= %s AND t.tanggal_transaksi < %s
        """
        cursor.execute(query3, (tanggal_awal, tanggal_akhir))
        hasil = cursor.fetchone()
        total_pendapatan = hasil[0] if hasil[0] != None else 0

        # Query 4: Biaya Tenaga & Operasional
        query4 = """
            SELECT SUM(biaya_tenaga + biaya_operasional)
            FROM produksi
            WHERE tanggal_produksi >= %s AND tanggal_produksi < %s
        """
        cursor.execute(query4, (tanggal_awal, tanggal_akhir))
        hasil = cursor.fetchone()
        biaya_tenaga_op = hasil[0] if hasil[0] != None else 0

        # Query 5: Biaya Bahan
        query5 = """
            SELECT SUM(biaya_bahan)
            FROM bahan_produksi bp
            JOIN produksi p ON bp.id_produksi = p.id_produksi
            WHERE p.tanggal_produksi >= %s AND p.tanggal_produksi < %s
        """
        cursor.execute(query5, (tanggal_awal, tanggal_akhir))
        hasil = cursor.fetchone()
        biaya_bahan = hasil[0] if hasil[0] != None else 0

        total_biaya = biaya_tenaga_op + biaya_bahan
        total_laba = total_pendapatan - total_biaya

        print("\n" + "="*60)
        print("HASIL LAPORAN KEUANGAN")
        print("="*60)
        print(f"Periode: {tanggal_awal} s/d {tanggal_akhir}")
        print("="*60)

        data_laporan = [
            ["Total Produksi", f"{total_produksi} kg"],
            ["Total Penjualan", f"{total_penjualan} unit"],
            ["Total Pendapatan", f"Rp {total_pendapatan:,.0f}"],
            ["Total Biaya", f"Rp {total_biaya:,.0f}"],
            ["Total Laba", f"Rp {total_laba:,.0f}"]
        ]

        print(tabulate(data_laporan, headers=["Keterangan", "Jumlah"], tablefmt="grid"))
        print("="*60)

        # Query Margin Produk
        print("\nProduk Terlaris Berdasarkan Pendapatan")
        query_margin = """
            SELECT 
                p.nama_produk,
                SUM(dt.subtotal) AS total_pendapatan,
                SUM(dt.kuantitas) AS total_terjual,
                AVG(dt.subtotal / dt.kuantitas) AS harga_rata_rata
            FROM detail_transaksi dt
            JOIN transaksi t ON dt.id_transaksi = t.id_transaksi
            JOIN produk p ON dt.id_produk = p.id_produk
            WHERE t.tanggal_transaksi >= %s 
              AND t.tanggal_transaksi < %s
            GROUP BY p.nama_produk
            HAVING SUM(dt.subtotal) > 0
            ORDER BY total_pendapatan DESC
        """
        cursor.execute(query_margin, (tanggal_awal, tanggal_akhir))
        data_margin = cursor.fetchall()

        if len(data_margin) == 0:
            print("Tidak ada data penjualan pada periode ini")
        else:
            tabel_margin = []
            for row in data_margin:
                nama_produk = row[0]
                pendapatan = row[1]
                jumlah_terjual = row[2]
                harga_rata = row[3]
                tabel_margin.append([
                    nama_produk, 
                    f"Rp {pendapatan:,.0f}",
                    f"{jumlah_terjual} unit",
                    f"Rp {harga_rata:,.0f}"
                ])

            print(tabulate(tabel_margin, headers=["Produk", "Total Pendapatan", "Jumlah Terjual", "Harga Rata-rata"], tablefmt="grid"))

        # Simpan laporan tahunan
        if pilihan == '2':
            while True:
                simpan = input("\nSimpan laporan ke file? (y/n): ").strip().lower()
                if not simpan:
                    print("Input tidak boleh kosong!\n")
                    continue
                if simpan in ['y', 'n']:
                    break
                else:
                    print("Input tidak valid! Masukkan 'y' atau 'n'.\n")
            
            if simpan == 'y':
                nama_file = f"Laporan_Tahunan_{tahun}.txt"
                with open(nama_file, 'w') as file:
                    file.write("="*60 + "\n")
                    file.write("LAPORAN KEUANGAN TAHUNAN\n")
                    file.write("="*60 + "\n")
                    file.write(f"Tahun: {tahun}\n")
                    file.write(f"Periode: {tanggal_awal} s/d {tanggal_akhir}\n")
                    file.write("="*60 + "\n\n")
                    file.write(tabulate(data_laporan, headers=["Keterangan", "Jumlah"], tablefmt="grid"))
                    file.write("\n" + "="*60 + "\n")
                    file.write("\nProduk Terlaris Berdasarkan Pendapatan\n")
                    if len(data_margin) > 0:
                        file.write(tabulate(tabel_margin, headers=["Produk", "Total Pendapatan", "Jumlah Terjual", "Harga Rata-rata"], tablefmt="grid"))
                    else:
                        file.write("Tidak ada data penjualan pada periode ini")
                    file.write("\n" + "="*60 + "\n")
                print(f"\n✓ Laporan berhasil disimpan ke {nama_file}")

    except Exception as e:
        print(f"\nTerjadi kesalahan saat membuat laporan: {e}")
    finally:
        cursor.close()
        connection.close()
    kembali()

#fungsi untuk keluar dari akun dan mengakhiri sesi login pengguna
def logout():
    clear_terminal()
    print("""
==============================
           Logout
==============================
""")
    
    while True:
        konfirmasi = input("Apakah Anda yakin ingin logout? (Ya/Tidak): ").strip()
        
        if not konfirmasi:
            print("Input tidak boleh kosong! Silakan masukkan 'Ya' atau 'Tidak'.\n")
            continue
        
        if konfirmasi.lower() in ['ya', 'tidak']:
            if konfirmasi.lower() == 'ya':
                print("\nLogout berhasil!")
                print("Terima kasih telah menggunakan aplikasi.")
                exit()  
            else:
                print("\nLogout dibatalkan.")
                print("Kembali ke menu...")
                return False
        else:
            print(f"Input '{konfirmasi}' tidak valid! Silakan masukkan 'Ya' atau 'Tidak'.\n")

#fungsi utama yang menjalankan keseluruhan sistem aplikasi
def main():
    id_user, role = None, None
    while True:
        if id_user is None:
            id_user, role = menu_awal()
        else:
            if role == 1:
                menu_admin(id_user)
            elif role == 2:
                menu_pembeli(id_user)

main()