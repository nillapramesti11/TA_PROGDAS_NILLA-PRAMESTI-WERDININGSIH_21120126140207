import tkinter as tk
from tkinter import ttk, messagebox


class CatatanJajan:
    def __init__(self, nama_item, nominal):
        self.nama_item = nama_item
        self.nominal = nominal

    def get_kategori(self):
        return "Umum"

    def hitung_biaya_efektif(self):
        return self.nominal

    def format_baris(self, nomor):
        return f"{nomor}. [{self.get_kategori()}] {self.nama_item} - Rp{self.nominal:,}"


class JajanMakanMinum(CatatanJajan):
    def __init__(self, nama_item, nominal):
        super().__init__(nama_item, nominal)

    def get_kategori(self):
        return "Makan/Minum"


class JajanCemilan(CatatanJajan):
    def __init__(self, nama_item, nominal):
        super().__init__(nama_item, nominal)

    def get_kategori(self):
        return "Cemilan"


batas_anggaran_mingguan = 500000  
daftar_jajan = []                 


def hitung_total_terpakai():
    total = 0
    for item in daftar_jajan:
        total += item.hitung_biaya_efektif()
    return total


def hitung_sisa_anggaran():
    return batas_anggaran_mingguan - hitung_total_terpakai()


def tentukan_status_anggaran(total_terpakai):
    if batas_anggaran_mingguan <= 0:
        return "Batas Belum Diatur"

    persen_terpakai = (total_terpakai / batas_anggaran_mingguan) * 100  

    if persen_terpakai > 100:
        return f"Melebihi Batas ({persen_terpakai:.1f}% terpakai)"
    elif persen_terpakai >= 75:
        return f"Hati-Hati ({persen_terpakai:.1f}% terpakai)"
    else:
        return f"Aman ({persen_terpakai:.1f}% terpakai)"


def perbarui_rekap():
    total = hitung_total_terpakai()
    sisa = hitung_sisa_anggaran()
    status = tentukan_status_anggaran(total)

    teks_rekap = (
        f"Batas Mingguan : Rp{batas_anggaran_mingguan:,}\n"
        f"Total Jajan    : Rp{total:,}\n"
        f"Sisa Anggaran  : Rp{sisa:,}\n"
        f"Status         : {status}\n"
        f"{'-' * 50}\n"
        f"Riwayat Jajan:\n"
    )

    if len(daftar_jajan) == 0:
        teks_rekap += "Belum ada catatan jajan."
    else:
        for indeks, item in enumerate(daftar_jajan, start=1):
            teks_rekap += item.format_baris(indeks) + "\n"

    area_rekap.config(state="normal")
    area_rekap.delete("1.0", tk.END)
    area_rekap.insert(tk.END, teks_rekap)
    area_rekap.config(state="disabled")


def perbarui_batas_anggaran():
    global batas_anggaran_mingguan
    input_batas = entry_batas.get().strip()

    if not input_batas.isdigit() or int(input_batas) <= 0:
        messagebox.showwarning(
            "Input Tidak Valid",
            "Masukkan batas anggaran mingguan berupa angka positif."
        )
        return

    batas_anggaran_mingguan = int(input_batas)
    perbarui_rekap()


def tambah_jajan():
    nama_item = entry_item.get().strip()
    nominal_teks = entry_nominal.get().strip()
    kategori = combo_kategori.get()

    if nama_item == "" or nominal_teks == "":
        messagebox.showwarning(
            "Data Belum Lengkap",
            "Nama item dan nominal jajan wajib diisi."
        )
        return

    if not nominal_teks.isdigit() or int(nominal_teks) <= 0:
        messagebox.showwarning(
            "Nominal Tidak Valid",
            "Nominal harus berupa angka lebih dari 0."
        )
        return

    nominal = int(nominal_teks)

    if kategori == "Cemilan":
        catatan_baru = JajanCemilan(nama_item, nominal)
    else:
        catatan_baru = JajanMakanMinum(nama_item, nominal)

    daftar_jajan.append(catatan_baru)

    entry_item.delete(0, tk.END)
    entry_nominal.delete(0, tk.END)
    perbarui_rekap()

warna_bg = "#FFF7F7"       
warna_panel = "#3D0202"     
warna_tombol = "#864646"    
warna_teks = "#AB8282"   
warna_teks_tombol = "#3D0202"

root = tk.Tk()
root.title("SnackBudget - Pencatat Jajan & Sisa Uang Saku")
root.geometry("560x400")
root.resizable(False, False)
root.configure(bg=warna_bg)

frame_batas = tk.Frame(root, bg=warna_panel, padx=14, pady=10)
frame_batas.pack(fill="x", padx=12, pady=(12, 6))

tk.Label(frame_batas, text="Batas Mingguan (Rp):", bg=warna_panel, fg=warna_teks).pack(side="left")
entry_batas = tk.Entry(frame_batas, width=15, bg="#FFFFFF", fg=warna_teks)
entry_batas.insert(0, str(batas_anggaran_mingguan))
entry_batas.pack(side="left", padx=6)

btn_set_batas = tk.Button(
    frame_batas,
    text="Set Batas",
    bg=warna_tombol,
    fg=warna_teks_tombol,
    activebackground="#FFFFFF",
    activeforeground=warna_teks_tombol,
    command=perbarui_batas_anggaran
)
btn_set_batas.pack(side="left")

# Baris 2: Form Tambah Jajan
frame_input = tk.Frame(root, bg=warna_panel, padx=14, pady=8)
frame_input.pack(fill="x", padx=12, pady=6)

tk.Label(frame_input, text="Item:", bg=warna_panel, fg=warna_teks).grid(row=0, column=0, sticky="w")
entry_item = tk.Entry(frame_input, width=18, bg="#FFFFFF", fg=warna_teks)
entry_item.grid(row=0, column=1, padx=(4, 10))

tk.Label(frame_input, text="Nominal:", bg=warna_panel, fg=warna_teks).grid(row=0, column=2, sticky="w")
entry_nominal = tk.Entry(frame_input, width=12, bg="#FFFFFF", fg=warna_teks)
entry_nominal.grid(row=0, column=3, padx=(4, 10))

tk.Label(frame_input, text="Kategori:", bg=warna_panel, fg=warna_teks).grid(row=0, column=4, sticky="w")
combo_kategori = ttk.Combobox(
    frame_input,
    values=["Makan/Minum", "Cemilan"],
    state="readonly",
    width=13
)
combo_kategori.current(0)
combo_kategori.grid(row=0, column=5, padx=4)

btn_tambah = tk.Button(
    frame_input,
    text="Catat Jajan",
    bg=warna_tombol,
    fg=warna_teks_tombol,
    activebackground="#FFFFFF",
    activeforeground=warna_teks_tombol,
    command=tambah_jajan
)
btn_tambah.grid(row=1, column=0, columnspan=6, pady=(10, 4))

frame_output = tk.Frame(root, bg=warna_bg, padx=14, pady=4)
frame_output.pack(fill="both", expand=True, padx=12, pady=(0, 12))

area_rekap = tk.Text(
    frame_output,
    height=12,
    font=("Times New Roman", 12),
    state="disabled",
    bg="#FFFFFF",
    fg=warna_teks,
    relief="solid",
    borderwidth=1
)
area_rekap.pack(fill="both", expand=True)

perbarui_rekap()
root.mainloop()