import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from tkinter import ttk as tkttk

# =====================================
# DATA
# =====================================

data_peminjam = []


# =====================================
# HITUNG BUNGA & CICILAN
# =====================================

def hitung_cicilan(pinjaman, tenor):
    bunga = pinjaman * 0.1
    total = pinjaman + bunga
    cicilan = total / tenor
    return bunga, cicilan


# =====================================
# REFRESH TABEL
# =====================================

def refresh_table():
    for item in tree.get_children():
        tree.delete(item)

    for i, data in enumerate(data_peminjam):

        bunga, cicilan = hitung_cicilan(
            data["pinjaman"],
            data["tenor"]
        )

        tree.insert(
            "",
            "end",
            values=(
                i + 1,
                data["nama"],
                f"Rp{data['pinjaman']:,.0f}",
                data["tenor"],
                data["status"],
                f"Rp{bunga:,.0f}",
                f"Rp{cicilan:,.0f}"
            )
        )


# =====================================
# CLEAR FORM
# =====================================

def clear_form():
    entry_nama.delete(0, "end")
    entry_pinjaman.delete(0, "end")
    entry_tenor.delete(0, "end")


# =====================================
# TAMBAH DATA
# =====================================

def tambah_data():

    try:
        nama = entry_nama.get()

        pinjaman = float(
            entry_pinjaman.get()
        )

        tenor = int(
            entry_tenor.get()
        )

        status = combo_status.get()

        data_peminjam.append({
            "nama": nama,
            "pinjaman": pinjaman,
            "tenor": tenor,
            "status": status
        })

        refresh_table()
        update_dashboard()
        clear_form()

    except:
        messagebox.showerror(
            "Error",
            "Input tidak valid!"
        )


# =====================================
# HAPUS DATA
# =====================================

def hapus_data():

    selected = tree.focus()

    if not selected:
        messagebox.showwarning(
            "Peringatan",
            "Pilih data terlebih dahulu!"
        )
        return

    index = int(
        tree.item(selected)["values"][0]
    ) - 1

    data_peminjam.pop(index)

    refresh_table()
    update_dashboard()


# =====================================
# PILIH DATA
# =====================================

def pilih_data(event):

    selected = tree.focus()

    if selected:

        values = tree.item(
            selected,
            "values"
        )

        entry_nama.delete(0, "end")
        entry_pinjaman.delete(0, "end")
        entry_tenor.delete(0, "end")

        entry_nama.insert(0, values[1])

        nilai_pinjaman = values[2]
        nilai_pinjaman = nilai_pinjaman.replace("Rp", "")
        nilai_pinjaman = nilai_pinjaman.replace(",", "")

        entry_pinjaman.insert(0, nilai_pinjaman)

        entry_tenor.insert(0, values[3])

        combo_status.set(values[4])


# =====================================
# UPDATE DATA
# =====================================

def update_data():

    selected = tree.focus()

    if not selected:
        messagebox.showwarning(
            "Peringatan",
            "Pilih data yang ingin diubah!"
        )
        return

    index = int(
        tree.item(selected)["values"][0]
    ) - 1

    data_peminjam[index] = {
        "nama": entry_nama.get(),
        "pinjaman": float(entry_pinjaman.get()),
        "tenor": int(entry_tenor.get()),
        "status": combo_status.get()
    }

    refresh_table()
    update_dashboard()


# =====================================
# SEQUENTIAL SEARCH
# =====================================

def sequential_search():

    target = entry_cari.get().lower()

    for data in data_peminjam:

        if data["nama"].lower() == target:

            messagebox.showinfo(
                "Ditemukan",
                f"{data['nama']} ditemukan!"
            )

            return

    messagebox.showinfo(
        "Info",
        "Data tidak ditemukan!"
    )


# =====================================
# BINARY SEARCH
# =====================================

def binary_search():

    target = entry_cari.get().lower()

    sorted_data = sorted(
        data_peminjam,
        key=lambda x: x["nama"]
    )

    left = 0
    right = len(sorted_data) - 1

    while left <= right:

        mid = (left + right) // 2

        nama = sorted_data[mid]["nama"].lower()

        if nama == target:

            messagebox.showinfo(
                "Ditemukan",
                f"{sorted_data[mid]['nama']} ditemukan!"
            )

            return

        elif nama < target:
            left = mid + 1

        else:
            right = mid - 1

    messagebox.showinfo(
        "Info",
        "Data tidak ditemukan!"
    )


# =====================================
# SELECTION SORT
# =====================================

def selection_sort():

    n = len(data_peminjam)

    for i in range(n):

        min_idx = i

        for j in range(i + 1, n):

            if data_peminjam[j]["pinjaman"] < data_peminjam[min_idx]["pinjaman"]:

                min_idx = j

        data_peminjam[i], data_peminjam[min_idx] = (
            data_peminjam[min_idx],
            data_peminjam[i]
        )

    refresh_table()


# =====================================
# INSERTION SORT
# =====================================

def insertion_sort():

    for i in range(1, len(data_peminjam)):

        key = data_peminjam[i]

        j = i - 1

        while j >= 0 and key["tenor"] < data_peminjam[j]["tenor"]:

            data_peminjam[j + 1] = data_peminjam[j]

            j -= 1

        data_peminjam[j + 1] = key

    refresh_table()


# =====================================
# RINGKASAN PINJAMAN
# =====================================

def lihat_ringkasan():

    total_lunas = 0
    total_belum_lunas = 0

    for data in data_peminjam:

        if data["status"] == "Lunas":
            total_lunas += data["pinjaman"]

        elif data["status"] == "Belum Lunas":
            total_belum_lunas += data["pinjaman"]

    messagebox.showinfo(
        "Ringkasan Pinjaman",
        f"Total Pinjaman Lunas : Rp{total_lunas:,.0f}\n\n"
        f"Total Pinjaman Belum Lunas : Rp{total_belum_lunas:,.0f}"
    )

# =====================================
# DASHBOARD OWNER
# =====================================

def update_dashboard():

    jumlah_lunas = 0
    jumlah_belum_lunas = 0

    total_lunas = 0
    total_belum_lunas = 0

    for data in data_peminjam:

        if data["status"] == "Lunas":
            jumlah_lunas += 1
            total_lunas += data["pinjaman"]

        else:
            jumlah_belum_lunas += 1
            total_belum_lunas += data["pinjaman"]

    total_nasabah = jumlah_lunas + jumlah_belum_lunas
    total_pinjaman = total_lunas + total_belum_lunas

    label_dashboard.config(
        text=
        f"===== DASHBOARD OWNER =====\n\n"
        f"Total Nasabah : {total_nasabah}\n"
        f"Nasabah Lunas : {jumlah_lunas}\n"
        f"Nasabah Belum Lunas : {jumlah_belum_lunas}\n\n"
        f"Total Pinjaman : Rp{total_pinjaman:,.0f}\n"
        f"Total Pinjaman Lunas : Rp{total_lunas:,.0f}\n"
        f"Total Belum Lunas : Rp{total_belum_lunas:,.0f}"
    )

# =====================================
# GUI
# =====================================

app = ttk.Window(
    title="Simulasi Pinjaman",
    themename="flatly",
    size=(1100, 700)
)

frame = ttk.LabelFrame(
    app,
    text="Data Peminjam"
)

frame.pack(
    fill="x",
    padx=10,
    pady=10
)

# Nama

ttk.Label(
    frame,
    text="Nama"
).grid(row=0, column=0, padx=5, pady=5)

entry_nama = ttk.Entry(frame)
entry_nama.grid(row=0, column=1)

# Pinjaman

ttk.Label(
    frame,
    text="Jumlah Pinjaman"
).grid(row=1, column=0)

entry_pinjaman = ttk.Entry(frame)
entry_pinjaman.grid(row=1, column=1)

# Tenor

ttk.Label(
    frame,
    text="Tenor"
).grid(row=2, column=0)

entry_tenor = ttk.Entry(frame)
entry_tenor.grid(row=2, column=1)

# Status

ttk.Label(
    frame,
    text="Status"
).grid(row=3, column=0)

combo_status = ttk.Combobox(
    frame,
    values=[
        "Lunas",
        "Belum Lunas"
    ]
)

combo_status.grid(
    row=3,
    column=1
)

# Tombol CRUD

ttk.Button(
    frame,
    text="Tambah",
    command=tambah_data,
    bootstyle="success"
).grid(row=4, column=0, pady=10)

ttk.Button(
    frame,
    text="Update",
    command=update_data,
    bootstyle="warning"
).grid(row=4, column=1)

ttk.Button(
    frame,
    text="Hapus",
    command=hapus_data,
    bootstyle="danger"
).grid(row=4, column=2)

# SEARCH

ttk.Label(
    app,
    text="Cari Nama"
).pack()

entry_cari = ttk.Entry(app)
entry_cari.pack()

ttk.Button(
    app,
    text="Sequential Search",
    command=sequential_search
).pack(pady=3)

ttk.Button(
    app,
    text="Binary Search",
    command=binary_search
).pack(pady=3)

# SORT

ttk.Button(
    app,
    text="Selection Sort (Pinjaman)",
    command=selection_sort
).pack(pady=3)

ttk.Button(
    app,
    text="Insertion Sort (Tenor)",
    command=insertion_sort
).pack(pady=3)

ttk.Button(
    app,
    text="Lihat Ringkasan Pinjaman",
    command=lihat_ringkasan,
    bootstyle="info"
).pack(pady=5)

# TABEL

kolom = (
    "No",
    "Nama",
    "Pinjaman",
    "Tenor",
    "Status",
    "Bunga",
    "Cicilan"
)

tree = tkttk.Treeview(
    app,
    columns=kolom,
    show="headings"
)

for col in kolom:
    tree.heading(col, text=col)

tree.pack(
    fill="both",
    expand=True,
    padx=10,
    pady=10
)

tree.bind(
    "<<TreeviewSelect>>",
    pilih_data
)

ttk.Separator(app).pack(
    fill="x",
    padx=10,
    pady=10
)

label_dashboard = ttk.Label(
    app,
    text="===== DASHBOARD OWNER =====",
    font=("Arial", 11)
)

label_dashboard.pack(pady=10)

update_dashboard()

app.mainloop()