import time

def tampilkan_papan(papan):
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            print(papan[i][j], end=" ")
        print()

def validasi_nilai(papan, baris, kolom, angka):
    for j in range(9):
        if papan[baris][j] == angka:
            return False
    
    for i in range(9):
        if papan[i][kolom] == angka:
            return False
    
    baris_subPapan = 3 * (baris // 3)
    kolom_subPapan = 3 * (kolom // 3)
    for i in range(baris_subPapan, baris_subPapan + 3):
        for j in range(kolom_subPapan, kolom_subPapan + 3):
            if papan[i][j] == angka:
                return False
    
    return True

def cari_sel_kosong(papan):
    for i in range(9):
        for j in range(9):
            if papan[i][j] == ".":
                return (i, j)
    return None

def penyelesaian_sudoku(papan):
    sel_kosong = cari_sel_kosong(papan)
    
    if sel_kosong == None:
        return True
    
    baris = sel_kosong[0]
    kolom = sel_kosong[1]
    
    for angka in range(1, 10):
        if validasi_nilai(papan, baris, kolom, angka):
            papan[baris][kolom] = angka
            
            if penyelesaian_sudoku(papan):
                return True
            
            papan[baris][kolom] = "."
    
    return False

def mulai():
    print("=" * 40)
    print("    PROGRAM PENYELESAIAN SUDOKU 9x9")
    print("=" * 40)
    print("\nMasukkan papan Sudoku.")
    print("Gunakan angka 1-9 atau titik (.) untuk sel kosong.")
    print("Pisahkan setiap angka dengan spasi.\n")
    
    papan = []
    syarat_angka=["1","2","3","4","5","6","7","8","9"]
    for i in range(9):
        while True:
            input_baris = input(f"Baris ke-{i+1}: ").strip().split()
            
            if len(input_baris) != 9:
                print(f"Error: Harus 9 kolom! Anda memasukkan {len(input_baris)} kolom. Coba lagi.")
                continue
            
            baris_awal= []
            valid = True
            
            for j in range(9):
                elemen= input_baris[j]
                if elemen == ".":
                    baris_awal.append(".")
                elif elemen in syarat_angka:
                    baris_awal.append(int(elemen))
                else:
                    print(f"Error: '{elemen}' tidak valid. Gunakan angka 1-9 atau titik (.)")
                    valid = False
                    break
            
            if valid:
                papan.append(baris_awal)
                break
    
    print("\n" + "=" * 40)
    print("PAPAN AWAL:")
    print("=" * 40)
    tampilkan_papan(papan)
    
    print("\n" + "=" * 40)
    print("MENYELESAIKAN SUDOKU", end="")
    for i in range(3):
        print(".",end="", flush=True)
        time.sleep(1.0)
    print("\n" + "=" * 40)
    
    if penyelesaian_sudoku(papan):
        print("\nSOLUSI DITEMUKAN:\n")
        tampilkan_papan(papan)
    else:
        print("\nTidak ada solusi untuk papan Sudoku ini.")
    print()
    
mulai()