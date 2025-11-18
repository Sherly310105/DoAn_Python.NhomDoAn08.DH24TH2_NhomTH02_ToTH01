import tkinter as tk
from tkinter import ttk, messagebox
from tkcalendar import DateEntry
import pyodbc

# --- KẾT NỐI SQL SERVER ---
def connect_db():
    return pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=DESKTOP-L92CMC2\\SQLEXPRESS;"
        "DATABASE=QL_VATLIEU;"
        "Trusted_Connection=yes;"
    )

# --- Căn giữa cửa sổ ---
def center_window(win, w=900, h=620):
    ws = win.winfo_screenwidth()
    hs = win.winfo_screenheight()
    x = (ws // 2) - (w // 2)
    y = (hs // 2) - (h // 2)
    win.geometry(f"{w}x{h}+{x}+{y}")

# --- Cửa sổ chính ---
root = tk.Tk()
root.title("Quản lý vật liệu xây dựng")
center_window(root, 1100, 700)
root.resizable(False, False)

# --- Tiêu đề ---
lbl_title = tk.Label(root, text="QUẢN LÝ CỬA HÀNG VẬT LIỆU XÂY DỰNG", 
    font=("Arial", 18, "bold"), fg="#003366")
lbl_title.pack(pady=10)

# --- Frame tìm kiếm ---
frame_search = tk.Frame(root)
frame_search.pack(pady=5, padx=10, fill="x")

tk.Label(frame_search, text="Tìm kiếm:").pack(side="left", padx=5)
entry_search = tk.Entry(frame_search, width=40)
entry_search.pack(side="left", padx=5)

# --- Frame nhập thông tin ---
frame_info = tk.Frame(root)
frame_info.pack(pady=5, padx=10, fill="x")

tk.Label(frame_info, text="Mã số").grid(row=0, column=0, padx=5, pady=5, sticky="w")
entry_maso = tk.Entry(frame_info, width=20)
entry_maso.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame_info, text="Tên vật liệu").grid(row=0, column=2, padx=5, pady=5, sticky="w")
entry_tenvatlieu = tk.Entry(frame_info, width=30)
entry_tenvatlieu.grid(row=0, column=3, padx=5, pady=5)

tk.Label(frame_info, text="Loại vật liệu").grid(row=1, column=0, padx=5, pady=5, sticky="w")
loai_combobox = ttk.Combobox(frame_info, width=20)
loai_combobox.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame_info, text="Đơn vị tính").grid(row=1, column=2, padx=5, pady=5, sticky="w")
cbb_donvitinh = ttk.Combobox(frame_info, width=20,
    values=["Bao", "Kg", "Tấn", "Khối", "Viên", "Cây", "Tấm", "Mét", "Thùng", "Cuộn", "Hộp"])
cbb_donvitinh.current(0)
cbb_donvitinh.grid(row=1, column=3, padx=5, pady=5)

tk.Label(frame_info, text="Số lượng").grid(row=2, column=0, padx=5, pady=5, sticky="w")
entry_soluong = tk.Entry(frame_info, width=20)
entry_soluong.grid(row=2, column=1, padx=5, pady=5)

tk.Label(frame_info, text="Đơn giá (VNĐ)").grid(row=2, column=2, padx=5, pady=5, sticky="w")
entry_dongia = tk.Entry(frame_info, width=30)
entry_dongia.grid(row=2, column=3, padx=5, pady=5)

tk.Label(frame_info, text="Nhà cung cấp").grid(row=3, column=0, padx=5, pady=5, sticky="w")
entry_nhacungcap = tk.Entry(frame_info, width=40)
entry_nhacungcap.grid(row=3, column=1, padx=5, pady=5, columnspan=3, sticky="w")

tk.Label(frame_info, text="Mã khách hàng").grid(row=4, column=0, padx=5, pady=5, sticky="w")
entry_makh = tk.Entry(frame_info, width=20)
entry_makh.grid(row=4, column=1, padx=5, pady=5)

tk.Label(frame_info, text="Tên khách hàng").grid(row=4, column=2, padx=5, pady=5, sticky="w")
entry_tenkh = tk.Entry(frame_info, width=30)
entry_tenkh.grid(row=4, column=3, padx=5, pady=5)

tk.Label(frame_info, text="Ngày nhập").grid(row=5, column=0, padx=5, pady=5, sticky="w")
date_entry = DateEntry(frame_info, width=18, date_pattern="yyyy-mm-dd")
date_entry.grid(row=5, column=1, padx=5, pady=5)

#---load loại sản phẩm----
def load_loai():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT TenLoai FROM LoaiSanPham")
    loai_list = [row[0] for row in cur.fetchall()]
    loai_combobox["values"] = loai_list
    if loai_list:
        loai_combobox.current(0)
    conn.close()

load_loai()

# --- Danh sách vật liệu ---
tk.Label(root, text="Danh sách vật liệu", font=("Arial", 11, "bold")).pack(pady=5, anchor="w", padx=10)
columns = ("maso", "tenvatlieu", "loaivatlieu", "donvitinh", "soluong","dongia", "nhacungcap", "ngaynhap", "makh", "tenkh")
tree = ttk.Treeview(root, columns=columns, show="headings", height=12)
# Tiêu đề 
titles = ["Mã số", "Tên vật liệu", "Loại", "ĐVT", "Số lượng", "Đơn giá", "Nhà cung cấp","Ngày nhập", "Mã KH", "Tên KH"]
for col, t in zip(columns, titles):
    tree.heading(col, text=t)

tree.column("maso", width=80)
tree.column("tenvatlieu", width=150)
tree.column("loaivatlieu", width=120)
tree.column("donvitinh", width=70)
tree.column("soluong", width=70, anchor="center")
tree.column("dongia", width=90, anchor="e")
tree.column("nhacungcap", width=150)
tree.column("ngaynhap", width=100, anchor="center")
tree.column("makh", width=70, anchor="center")
tree.column("tenkh", width=150)

tree.pack(padx=10, pady=5, fill="both")
#---Hàm chức năng---
def clear_input():
    entry_maso.delete(0, tk.END)
    entry_tenvatlieu.delete(0, tk.END)
    loai_combobox.current(0)
    cbb_donvitinh.current(0)
    entry_soluong.delete(0, tk.END)
    entry_dongia.delete(0, tk.END)
    entry_nhacungcap.delete(0, tk.END)
    entry_makh.delete(0, tk.END)
    entry_tenkh.delete(0, tk.END)     
    date_entry.set_date("2024-01-01")

def load_data(): 
    for i in tree.get_children():
        tree.delete(i)

    conn = connect_db()
    cur = conn.cursor()
    
    try:
        cur.execute("""
            SELECT v.MaSo, v.TenVatLieu, l.TenLoai, v.DonViTinh,
                   v.SoLuong, v.DonGia, v.NhaCungCap, v.NgayNhap,
                   h.MaKH, k.TenKH
            FROM VatLieu v
            JOIN LoaiSanPham l ON v.MaLoai = l.MaLoai
            LEFT JOIN ChiTietHoaDon cthd ON v.MaSo = cthd.MaSo
            LEFT JOIN HoaDon h ON cthd.MaHD = h.MaHD
            LEFT JOIN KhachHang k ON h.MaKH = k.MaKH
        """)

        for row in cur.fetchall():
            # Chèn dữ liệu đúng thứ tự và xử lý None
            tree.insert("", tk.END, values=[
                str(row[0]).strip(),  # MaSo
                str(row[1]).strip(),  # TenVatLieu
                str(row[2]).strip(),  # TenLoai
                str(row[3]).strip(),  # DonViTinh
                str(row[4]).strip(),  # SoLuong
                str(row[5]).strip(),  # DonGia
                str(row[6]).strip(),  # NhaCungCap
                str(row[7]).strip(),  # NgayNhap
                str(row[8]).strip() if row[8] is not None else "",  # MaKH
                str(row[9]).strip() if row[9] is not None else ""   # TenKH
            ])
    except Exception as e:
        messagebox.showerror("Lỗi", f"{e}")
    finally:
        conn.close()

def them_vl():
    maso = entry_maso.get()
    ten = entry_tenvatlieu.get()
    loai = loai_combobox.get()
    dvt = cbb_donvitinh.get()
    soluong = entry_soluong.get()
    dongia = entry_dongia.get()
    ncc = entry_nhacungcap.get()
    ngay = date_entry.get()
    makh = entry_makh.get()
    tenkh = entry_tenkh.get()

    if "" in [maso, ten, soluong, dongia, makh, tenkh]:
        messagebox.showwarning("Thiếu dữ liệu", "Vui lòng nhập đầy đủ thông tin!")
        return

    try:
        soluong = float(soluong)
        dongia = float(dongia)
    except:
        messagebox.showerror("Lỗi", "Số lượng hoặc đơn giá không hợp lệ!")
        return

    tongtien = soluong * dongia

    conn = connect_db()
    cur = conn.cursor()

    try:
        # --- Lấy MaLoai ---
        cur.execute("SELECT MaLoai FROM LoaiSanPham WHERE TenLoai=?", (loai,))
        maloai = cur.fetchone()[0]

        # --- Thêm vật liệu ---
        cur.execute("""
            INSERT INTO VatLieu(MaSo, TenVatLieu, MaLoai, DonViTinh, SoLuong, DonGia, NhaCungCap, NgayNhap)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (maso, ten, maloai, dvt, soluong, dongia, ncc, ngay))

        # --- Thêm khách hàng nếu chưa tồn tại ---
        cur.execute("SELECT MaKH FROM KhachHang WHERE MaKH=?", (makh,))
        if not cur.fetchone():
            cur.execute("INSERT INTO KhachHang(MaKH, TenKH) VALUES (?, ?)", (makh, tenkh))

        # --- Tạo hóa đơn ---
        cur.execute("""
            INSERT INTO HoaDon(MaKH, NgayHD, NhaCungCap, TongTien)
            VALUES (?, ?, ?, ?)
        """, (makh, ngay, ncc, tongtien))

        # --- Lấy MaHD vừa tạo ---
        cur.execute("SELECT MAX(MaHD) FROM HoaDon")
        mahd = cur.fetchone()[0]

        # --- Thêm chi tiết hóa đơn ---
        cur.execute("""
            INSERT INTO ChiTietHoaDon(MaHD, MaSo, SoLuong, DonGia)
            VALUES (?, ?, ?, ?)
        """, (mahd, maso, soluong, dongia))

        conn.commit()
        load_data()
        clear_input()
        messagebox.showinfo("Thành công", "Đã thêm vật liệu và tạo hóa đơn!")

    except Exception as e:
        messagebox.showerror("Lỗi", f"{e}")
    finally:
        conn.close()

def xoa_vl():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Vui lòng chọn vật liệu để xóa!")
        return

    maso = tree.item(selected[0])["values"][0]

    conn = connect_db()
    cur = conn.cursor()
    try:
        # --- Xóa chi tiết hóa đơn liên quan vật liệu ---
        cur.execute("DELETE FROM ChiTietHoaDon WHERE MaSo=?", (maso,))

        # --- Xóa hóa đơn không còn chi tiết nào ---
        cur.execute("""
            DELETE FROM HoaDon 
            WHERE MaHD NOT IN (SELECT MaHD FROM ChiTietHoaDon)
        """)

        # --- Xóa vật liệu ---
        cur.execute("DELETE FROM VatLieu WHERE MaSo=?", (maso,))

        # --- Xóa khách hàng không còn hóa đơn nào ---
        cur.execute("""
            DELETE FROM KhachHang 
            WHERE MaKH NOT IN (SELECT MaKH FROM HoaDon)
        """)

        conn.commit()
        load_data()
        messagebox.showinfo("Thành công", "Đã xóa vật liệu và dọn dẹp dữ liệu liên quan!")
    except Exception as e:
        messagebox.showerror("Lỗi", f"{e}")
    finally:
        conn.close()

def sua_vl():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Hãy chọn vật liệu cần sửa!")
        return

    values = tree.item(selected[0])["values"]
    entry_maso.delete(0, tk.END)
    entry_maso.insert(0, values[0])

    entry_tenvatlieu.delete(0, tk.END)
    entry_tenvatlieu.insert(0, values[1])

    loai_combobox.set(values[2])
    cbb_donvitinh.set(values[3])

    entry_soluong.delete(0, tk.END)
    entry_soluong.insert(0, values[4])

    entry_dongia.delete(0, tk.END)
    entry_dongia.insert(0, values[5])

    entry_nhacungcap.delete(0, tk.END)
    entry_nhacungcap.insert(0, values[6])

    date_entry.set_date(values[7])

    entry_makh.delete(0, tk.END)    
    entry_makh.insert(0, values[8])

    entry_tenkh.delete(0, tk.END)    
    entry_tenkh.insert(0, values[9])

def luu_vl():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Hãy chọn vật liệu trước khi lưu!")
        return
    maso = entry_maso.get()
    ten = entry_tenvatlieu.get()
    loai = loai_combobox.get()
    dvt = cbb_donvitinh.get()
    soluong = entry_soluong.get()
    dongia = entry_dongia.get()
    ncc = entry_nhacungcap.get()
    ngay = date_entry.get()
    makh = entry_makh.get()
    tenkh = entry_tenkh.get()

    conn = connect_db()
    cur = conn.cursor()
    try:
        # --- Lấy MaLoai tương ứng ---
        cur.execute("SELECT MaLoai FROM LoaiSanPham WHERE TenLoai = ?", (loai,))
        maloai = cur.fetchone()[0]

        # --- Cập nhật vật liệu ---
        cur.execute("""
            UPDATE VatLieu SET TenVatLieu=?, MaLoai=?, DonViTinh=?, 
                SoLuong=?, DonGia=?, NhaCungCap=?, NgayNhap=?
            WHERE MaSo=?
        """, (ten, maloai, dvt, soluong, dongia, ncc, ngay, maso))
        # --- Cập nhật khách hàng ---
        cur.execute("""
            UPDATE KhachHang SET TenKH=? WHERE MaKH=?
        """, (tenkh, makh))
        # --- Cập nhật MaKH trong hóa đơn liên quan ---
        cur.execute("""
            UPDATE HoaDon SET MaKH=? 
            WHERE MaHD IN (SELECT MaHD FROM ChiTietHoaDon WHERE MaSo=?)
        """, (makh, maso))

        conn.commit()
        load_data()
        clear_input()
        messagebox.showinfo("Thành công", "Đã cập nhật dữ liệu!")

    except Exception as e:
        messagebox.showerror("Lỗi", f"{e}")
    finally:
        conn.close()

def tim_kiem():
    keyword = entry_search.get().strip()
    if keyword == "":
        messagebox.showwarning("Thiếu dữ liệu", "Hãy nhập từ khóa tìm kiếm!")
        return

    for i in tree.get_children():
        tree.delete(i)

    conn = connect_db()
    cur = conn.cursor()
    try:
        param = f"%{keyword}%"
        cur.execute("""
            SELECT v.MaSo, v.TenVatLieu, l.TenLoai, v.DonViTinh, v.SoLuong,
                   v.DonGia, v.NhaCungCap, v.NgayNhap
            FROM VatLieu v
            JOIN LoaiSanPham l ON v.MaLoai = l.MaLoai
            WHERE v.MaSo LIKE ? OR v.TenVatLieu LIKE ? OR l.TenLoai LIKE ?
        """, (param, param, param))

        rows = cur.fetchall()
        if not rows:
            messagebox.showinfo("Kết quả", "Không tìm thấy vật liệu phù hợp!")

        for row in rows:
            tree.insert("", tk.END, values=[str(r).strip() for r in row])

    except Exception as e:
        messagebox.showerror("Lỗi tìm kiếm", f"{e}")
    finally:
        conn.close()

def tinh_tien():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Chưa chọn", "Hãy chọn ít nhất một vật liệu để tính tiền!")
        return

    tong = 0
    for item in selected:
        values = tree.item(item)["values"]
        try:
            tong += float(values[4]) * float(values[5])
        except:
            continue

    messagebox.showinfo("Tổng tiền", f"Tổng tiền các vật liệu đã chọn: {tong:,.0f} VNĐ")

# --- Frame nút chức năng ---
frame_btn = tk.Frame(root)
frame_btn.pack(pady=5)

tk.Button(frame_btn, text="Thêm", width=10, command=them_vl).grid(row=0, column=0, padx=5)
tk.Button(frame_btn, text="Lưu", width=10, command=luu_vl).grid(row=0, column=1, padx=5)
tk.Button(frame_btn, text="Sửa", width=10, command=sua_vl).grid(row=0, column=2, padx=5)
tk.Button(frame_btn, text="Xóa", width=10, command=xoa_vl).grid(row=0, column=3, padx=5)
tk.Button(frame_btn, text="Clear", width=10, command=clear_input).grid(row=0, column=4, padx=5)
tk.Button(frame_search, text="Tìm", width=10, command=tim_kiem).pack(side="left", padx=5)
tk.Button(frame_btn, text="Tính tiền", width=10, command=tinh_tien).grid(row=0, column=6, padx=5)

load_data()
root.mainloop()
