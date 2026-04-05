def diagnosa_penyakit():
    print("=== Sistem Pakar Diagnosa Penyakit (Rule-Based) ===")
    print("Silakan jawab dengan 'ya' atau 'tidak' untuk setiap gejala.\n")

    # --- Tahap Input Gejala ---
    # Mengumpulkan semua data yang dibutuhkan oleh aturan R1-R4
    demam = input("Apakah Anda mengalami demam? ").lower()
    
    # Detail tambahan untuk membedakan R1 dengan R2, R3, R4
    demam_tinggi = "tidak"
    if demam == 'ya':
        demam_tinggi = input("Apakah demam tersebut tergolong tinggi? ").lower()

    batuk = input("Apakah Anda mengalami batuk? ").lower()
    pilek = input("Apakah Anda mengalami pilek? ").lower()
    sesak_napas = input("Apakah Anda mengalami sesak napas? ").lower()
    sakit_kepala = input("Apakah Anda mengalami sakit kepala? ").lower()
    nyeri_otot = input("Apakah Anda mengalami nyeri otot? ").lower()

    print("\n" + "="*30)
    print("HASIL DIAGNOSA:")

    # --- Tahap Inferensi (Logika IF-THEN) ---

    # R1: Demam ringan (tidak tinggi), pilek, dan batuk -> Flu
    if demam == 'ya' and demam_tinggi == 'tidak' and pilek == 'ya' and batuk == 'ya':
        print("Penyakit: FLU")
        print("Keterangan: Aturan R1 Aktif (Demam ringan, pilek, dan batuk).")

    # R2: Demam tinggi, batuk, dan sesak napas -> COVID
    elif demam_tinggi == 'ya' and batuk == 'ya' and sesak_napas == 'ya':
        print("Penyakit: COVID")
        print("Keterangan: Aturan R2 Aktif (Demam tinggi, batuk, dan sesak napas).")

    # R3: Demam tinggi, sakit kepala, dan nyeri otot -> COVID
    elif demam_tinggi == 'ya' and sakit_kepala == 'ya' and nyeri_otot == 'ya':
        print("Penyakit: COVID")
        print("Keterangan: Aturan R3 Aktif (Demam tinggi, sakit kepala, dan nyeri otot).")

    # R4: Demam tinggi tanpa gejala lain -> Demam Biasa
    # "Tanpa gejala lain" berarti batuk, pilek, sesak, pusing, dan nyeri otot semuanya 'tidak'
    elif (demam_tinggi == 'ya' and batuk == 'tidak' and pilek == 'tidak' and 
          sesak_napas == 'tidak' and sakit_kepala == 'tidak' and nyeri_otot == 'tidak'):
        print("Penyakit: DEMAM BIASA")
        print("Keterangan: Aturan R4 Aktif (Demam tinggi tanpa gejala penyerta).")

    # R5: Tidak sesuai aturan atau gejala tidak lengkap -> Pemeriksaan Lanjut
    else:
        print("Penyakit: PERLU PEMERIKSAAN LANJUT")
        print("Keterangan: Aturan R5 Aktif (Gejala tidak memenuhi kriteria aturan R1-R4).")

    print("="*30)

# Menjalankan Program
if __name__ == "__main__":
    diagnosa_penyakit()