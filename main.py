catatan = []
favorit_mapel = []

def tambah_catatan():
    print("\n--- Tambah Catatan Belajar ---")
    mapel = input("Masukkan nama mapel/mata pelajaran: ")
    topik = input("Masukkan topik yang dipelajari: ")
    
    while True:
        try:
            durasi = int(input("Masukkan durasi belajar (menit): "))
            if durasi <= 0:
                print("Durasi harus lebih dari 0!")
                continue
            break
        except ValueError:
            print("Input tidak valid! Masukkan angka.")
    
    # Menyimpan data ke dalam dictionary
    data_belajar = {
        "mapel": mapel,
        "topik": topik,
        "durasi": durasi
    }
    
    catatan.append(data_belajar)
    print(f"✓ Catatan untuk {mapel} telah disimpan!")


def lihat_catatan():
    print("\n" + "="*50)
    print("        DAFTAR CATATAN BELAJAR")
    print("="*50)
    
    if len(catatan) == 0:
        print("\n❌ Belum ada catatan. Tambahkan catatan terlebih dahulu!")
        return
    
    for i, item in enumerate(catatan, 1):
        print(f"\n📚 Catatan {i}:")
        print(f"   Mapel  : {item['mapel']}")
        print(f"   Topik  : {item['topik']}")
        print(f"   Durasi : {item['durasi']} menit")
        print("-" * 50)
    
    print(f"\nTotal catatan: {len(catatan)} entri")


def total_waktu():
    print("\n" + "="*50)
    print("        TOTAL WAKTU BELAJAR")
    print("="*50)
    
    if len(catatan) == 0:
        print("\n❌ Belum ada catatan belajar.")
        return
    
    total_menit = sum(item['durasi'] for item in catatan)
    jam = total_menit // 60
    menit = total_menit % 60
    
    print(f"\n⏱️  Total Waktu Belajar:")
    print(f"   {jam} jam {menit} menit")
    print(f"   (Total: {total_menit} menit)")
    print(f"\n📊 Statistik:")
    print(f"   Total catatan: {len(catatan)}")
    print(f"   Rata-rata per catatan: {total_menit // len(catatan)} menit")
    print("="*50)


def mapel_favorit():
    print("\n" + "="*50)
    print("        MAPEL FAVORIT")
    print("="*50)
    
    if len(catatan) == 0:
        print("\n❌ Belum ada catatan belajar.")
        return
    
    # Hitung total durasi per mapel
    durasi_mapel = {}
    for item in catatan:
        mapel = item['mapel']
        if mapel in durasi_mapel:
            durasi_mapel[mapel] += item['durasi']
        else:
            durasi_mapel[mapel] = item['durasi']
    
    # Urutkan berdasarkan durasi terbanyak
    mapel_urut = sorted(durasi_mapel.items(), key=lambda x: x[1], reverse=True)
    
    print("\n⭐ Mapel Berdasarkan Waktu Belajar:")
    for i, (mapel, durasi) in enumerate(mapel_urut, 1):
        jam = durasi // 60
        menit = durasi % 60
        print(f"   {i}. {mapel}: {jam}j {menit}m ({durasi} menit)")
    
    print(f"\n🏆 Mapel Favorit: {mapel_urut[0][0]}")
    print("="*50)


def menu():
    print("\n=== Study Log App ===")
    print("1. Tambah catatan belajar")
    print("2. Lihat catatan belajar")
    print("3. Total waktu belajar")
    print("4. Mapel Favorit")
    print("5. Keluar")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_catatan()
    elif pilihan == "2":
        lihat_catatan()
    elif pilihan == "3":
        total_waktu()
    elif pilihan == "4":
        mapel_favorit()
    elif pilihan == "5":
        print("Terima kasih, terus semangat belajar!")
        break
    else:
        print("Pilihan tidak valid")