daftar_mahasiswa = [
    {"nama": "Andi", "nilai": {"Tugas": 85, "UTS": 78, "UAS": 90}},
    {"nama": "Budi", "nilai": {"Tugas": 60, "UTS": 55, "UAS": 62}},
    {"nama": "Citra", "nilai": {"Tugas": 92, "UTS": 88, "UAS": 95}},
    {"nama": "Dewi", "nilai": {"Tugas": 70, "UTS": 68, "UAS": 66}},
    {"nama": "Eko", "nilai": {"Tugas": 45, "UTS": 50, "UAS": 48}},
    {"nama": "Fajar", "nilai": {"Tugas": 85, "UTS": 78, "UAS": 90}},
]

MATA_KULIAH = ["Tugas", "UTS", "UAS"]
NILAI_KKM = 65 


def hitung_rata_rata(mahasiswa):
    nilai = list(mahasiswa["nilai"].values())
    return sum(nilai) / len(nilai)


def tentukan_grade(rata_rata):
    if rata_rata >= 85:
        return "A"
    elif rata_rata >= 75:
        return "B"
    elif rata_rata >= 65:
        return "C"
    elif rata_rata >= 50:
        return "D"
    else:
        return "E"


def status_kelulusan(rata_rata):
    return "Lulus" if rata_rata >= NILAI_KKM else "Tidak Lulus"


def buat_rekap():
    """Hitung rata-rata, grade, status, dan ranking untuk semua mahasiswa.
    Mahasiswa dengan rata-rata sama mendapat ranking yang sama."""
    rekap = []
    for mahasiswa in daftar_mahasiswa:
        rata = hitung_rata_rata(mahasiswa)
        rekap.append({
            "nama": mahasiswa["nama"],
            "nilai": mahasiswa["nilai"],
            "rata_rata": rata,
            "grade": tentukan_grade(rata),
            "status": status_kelulusan(rata),
        })

    rekap.sort(key=lambda r: r["rata_rata"], reverse=True)

    for i, r in enumerate(rekap):
        if i > 0 and r["rata_rata"] == rekap[i - 1]["rata_rata"]:
            r["ranking"] = rekap[i - 1]["ranking"]
        else:
            r["ranking"] = i + 1
    return rekap


def tampilkan_rekap():
    rekap = buat_rekap()
    if not rekap:
        print("Belum ada data mahasiswa.")
        return

    print("\nREKAP NILAI KELAS")
    header = f"{'Rank':<5}{'Nama':<12}" + "".join(f"{m[:10]:<12}" for m in MATA_KULIAH)
    header += f"{'Rata-rata':<11}{'Grade':<7}{'Status'}"
    print(header)
    print("-" * len(header))
    for r in rekap:
        baris = f"{r['ranking']:<5}{r['nama']:<12}"
        baris += "".join(f"{r['nilai'][m]:<12}" for m in MATA_KULIAH)
        baris += f"{r['rata_rata']:<11.2f}{r['grade']:<7}{r['status']}"
        print(baris)


def tampilkan_kelulusan():
    rekap = buat_rekap()
    lulus = [r for r in rekap if r["status"] == "Lulus"]
    tidak_lulus = [r for r in rekap if r["status"] == "Tidak Lulus"]

    print(f"Mahasiswa yang LULUS ({len(lulus)} mahasiswa):")
    for r in lulus:
        print(f"- {r['nama']} (rata-rata {r['rata_rata']:.2f}, grade {r['grade']})")

    print(f"Mahasiswa yang TIDAK LULUS ({len(tidak_lulus)} mahasiswa):")
    for r in tidak_lulus:
        print(f"- {r['nama']} (rata-rata {r['rata_rata']:.2f}, grade {r['grade']})")


def tampilkan_statistik():
    rekap = buat_rekap()
    if not rekap:
        print("Belum ada data mahasiswa.")
        return

    semua_rata = [r["rata_rata"] for r in rekap]
    print("STATISTIK KELAS")
    print(f"Jumlah mahasiswa        : {len(rekap)}")
    print(f"Rata-rata kelas     : {sum(semua_rata) / len(semua_rata):.2f}")
    print(f"Nilai tertinggi     : {rekap[0]['nama']} ({rekap[0]['rata_rata']:.2f})")
    print(f"Nilai terendah      : {rekap[-1]['nama']} ({rekap[-1]['rata_rata']:.2f})")
    print(f"Persentase kelulusan: {sum(1 for r in rekap if r['status'] == 'Lulus') / len(rekap) * 100:.1f}%")


def input_nilai(matkul):
    while True:
        try:
            nilai = float(input(f"Nilai {matkul} (0-100): "))
            if 0 <= nilai <= 100:
                return nilai
            print("Nilai harus antara 0 dan 100.")
        except ValueError:
            print("Masukkan angka yang valid.")


def tambah_mahasiswa():
    nama = input("Nama mahasiswa: ").strip()
    if not nama:
        print("Nama tidak boleh kosong.")
        return
    if any(s["nama"].lower() == nama.lower() for s in daftar_mahasiswa):
        print(f"Mahasiswa dengan nama '{nama}' sudah ada.")
        return

    nilai = {matkul: input_nilai(matkul) for matkul in MATA_KULIAH}
    daftar_mahasiswa.append({"nama": nama, "nilai": nilai})
    print(f"Mahasiswa '{nama}' berhasil ditambahkan.")
def menu():
    while True:
        print("Rekap Nilai Kelas")
        print("1. Lihat rekap nilai (rata-rata, grade, ranking)")
        print("2. Lihat mahasiswa lulus dan tidak lulus")
        print("3. Lihat statistik kelas")
        print("4. Tambah mahasiswa")
        print("5. Close")
        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tampilkan_rekap()
        elif pilihan == "2":
            tampilkan_kelulusan()
        elif pilihan == "3":
            tampilkan_statistik()
        elif pilihan == "4":
            tambah_mahasiswa()
        elif pilihan == "5":
            print("Terima kasih telah menggunakan sistem rekap nilai.")
            break
        else:
            print("Pilihan tidak valid.")


if __name__ == "__main__":
    menu()
