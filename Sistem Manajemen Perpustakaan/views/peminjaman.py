import tkinter as tk
from tkinter import ttk, messagebox
import datetime
from views.style import *
from controllers.peminjaman import (
    add_peminjaman, get_peminjaman_history, get_available_books
)
from controllers.anggota import get_all_anggota

class PeminjamanView(tk.Frame):
    def __init__(self, parent):
        """
        Book loan transaction module view frame.
        Contains the transaction form (combobox selections) and the history list.
        """
        super().__init__(parent, bg=COLOR_BACKGROUND)
        
        # Configure Grid
        self.columnconfigure(0, weight=2) # Col 0: Form card
        self.columnconfigure(1, weight=1) # Col 1: Policy Info card
        self.rowconfigure(0, weight=0)     # Upper section (Form + Info)
        self.rowconfigure(1, weight=1)     # Lower section (History Table)
        
        # --- 1. Upper Section: Form & Info ---
        self.setup_form_card()
        self.setup_info_card()
        
        # --- 2. Lower Section: History List ---
        self.setup_history_card()
        
        # Initial data load
        self.load_data()
        
    def setup_form_card(self):
        """Build transaction fields panel."""
        self.form_card = create_card_frame(self)
        self.form_card.grid(row=0, column=0, padx=(0, 12), pady=(0, 16), sticky="nsew")
        
        self.form_inner = tk.Frame(self.form_card, bg=COLOR_SURFACE, padx=20, pady=20)
        self.form_inner.pack(fill="both", expand=True, padx=2, pady=2)
        
        self.form_title = tk.Label(
            self.form_inner, 
            text="Form Peminjaman Baru", 
            font=FONT_HEADLINE_MD, 
            bg=COLOR_SURFACE, 
            fg=COLOR_PRIMARY,
            anchor="w"
        )
        self.form_title.pack(fill="x", pady=(0, 12))
        
        # Form grid
        self.form_grid = tk.Frame(self.form_inner, bg=COLOR_SURFACE)
        self.form_grid.pack(fill="x", expand=True)
        self.form_grid.columnconfigure((0, 1), weight=1)
        
        # Select: Anggota
        self.lbl_anggota = tk.Label(self.form_grid, text="PILIH ANGGOTA", font=FONT_LABEL_XS, bg=COLOR_SURFACE, fg=COLOR_ON_SURFACE_VARIANT, anchor="w")
        self.lbl_anggota.grid(row=0, column=0, sticky="ew", padx=(0, 10), pady=(4, 2))
        self.combo_anggota = ttk.Combobox(self.form_grid, state="readonly")
        self.combo_anggota.grid(row=1, column=0, sticky="ew", padx=(0, 10), pady=(0, 12))
        
        # Select: Buku
        self.lbl_buku = tk.Label(self.form_grid, text="PILIH BUKU (STOK > 0)", font=FONT_LABEL_XS, bg=COLOR_SURFACE, fg=COLOR_ON_SURFACE_VARIANT, anchor="w")
        self.lbl_buku.grid(row=0, column=1, sticky="ew", padx=(10, 0), pady=(4, 2))
        self.combo_buku = ttk.Combobox(self.form_grid, state="readonly")
        self.combo_buku.grid(row=1, column=1, sticky="ew", padx=(10, 0), pady=(0, 12))
        
        # Input: Tanggal Pinjam
        self.lbl_tgl_pinjam = tk.Label(self.form_grid, text="TANGGAL PINJAM (DD-MM-YYYY)", font=FONT_LABEL_XS, bg=COLOR_SURFACE, fg=COLOR_ON_SURFACE_VARIANT, anchor="w")
        self.lbl_tgl_pinjam.grid(row=2, column=0, sticky="ew", padx=(0, 10), pady=(4, 2))
        self.border_pinjam, self.entry_tgl_pinjam = create_styled_entry(self.form_grid)
        self.border_pinjam.grid(row=3, column=0, sticky="ew", padx=(0, 10), pady=(0, 12))
        
        # Input: Tanggal Kembali
        self.lbl_tgl_kembali = tk.Label(self.form_grid, text="TANGGAL KEMBALI ESTIMASI (DD-MM-YYYY)", font=FONT_LABEL_XS, bg=COLOR_SURFACE, fg=COLOR_ON_SURFACE_VARIANT, anchor="w")
        self.lbl_tgl_kembali.grid(row=2, column=1, sticky="ew", padx=(10, 0), pady=(4, 2))
        self.border_kembali, self.entry_tgl_kembali = create_styled_entry(self.form_grid)
        self.border_kembali.grid(row=3, column=1, sticky="ew", padx=(10, 0), pady=(0, 12))
        
        # Actions Row
        self.act_frame = tk.Frame(self.form_inner, bg=COLOR_SURFACE)
        self.act_frame.pack(fill="x", pady=(12, 0))
        
        self.btn_pinjam = create_styled_button(self.act_frame, text="💾 Simpan Transaksi Peminjaman", command=self.handle_pinjam, style="primary")
        self.btn_pinjam.pack(side="right")
        
        self.btn_reset = create_styled_button(self.act_frame, text="🔄 Reset", command=self.handle_reset, style="secondary")
        self.btn_reset.pack(side="right", padx=(0, 12))
        
    def setup_info_card(self):
        """Build informative library policies panel."""
        self.info_card = create_card_frame(self)
        self.info_card.grid(row=0, column=1, padx=(12, 0), pady=(0, 16), sticky="nsew")
        
        self.info_inner = tk.Frame(self.info_card, bg=COLOR_SURFACE, padx=20, pady=20)
        self.info_inner.pack(fill="both", expand=True, padx=2, pady=2)
        
        self.info_title = tk.Label(
            self.info_inner, 
            text="Informasi Penting", 
            font=FONT_HEADLINE_MD, 
            bg=COLOR_SURFACE, 
            fg=COLOR_PRIMARY,
            anchor="w"
        )
        self.info_title.pack(fill="x", pady=(0, 12))
        
        policy_text = (
            "1. Pastikan buku yang akan dipinjam memiliki stok tersedia.\n\n"
            "2. Masa peminjaman standar adalah 7 hari kalender.\n\n"
            "3. Pastikan data anggota aktif dan sesuai sebelum menyimpan transaksi."
        )
        self.policy_lbl = tk.Label(
            self.info_inner, 
            text=policy_text, 
            font=FONT_BODY_SM, 
            bg=COLOR_SURFACE, 
            fg=COLOR_ON_SURFACE_VARIANT,
            justify="left",
            wraplength=200
        )
        self.policy_lbl.pack(anchor="w")

    def setup_history_card(self):
        """Build recent transactions history panel."""
        self.history_card = create_card_frame(self)
        self.history_card.grid(row=1, column=0, columnspan=2, pady=(16, 0), sticky="nsew")
        
        self.history_inner = tk.Frame(self.history_card, bg=COLOR_SURFACE, padx=20, pady=20)
        self.history_inner.pack(fill="both", expand=True, padx=2, pady=2)
        
        self.history_title = tk.Label(
            self.history_inner, 
            text="Riwayat Peminjaman Terbaru", 
            font=FONT_HEADLINE_MD, 
            bg=COLOR_SURFACE, 
            fg=COLOR_PRIMARY,
            anchor="w"
        )
        self.history_title.pack(fill="x", pady=(0, 12))
        
        # Table Frame
        self.table_frame = tk.Frame(self.history_inner, bg=COLOR_SURFACE)
        self.table_frame.pack(fill="both", expand=True)
        
        self.tree = ttk.Treeview(
            self.table_frame,
            columns=("id", "anggota", "buku", "tgl_pinjam", "tgl_kembali"),
            show="headings",
            selectmode="none"
        )
        self.tree.heading("id", text="ID PINJAM")
        self.tree.heading("anggota", text="NAMA ANGGOTA")
        self.tree.heading("buku", text="JUDUL BUKU")
        self.tree.heading("tgl_pinjam", text="TANGGAL PINJAM")
        self.tree.heading("tgl_kembali", text="TANGGAL KEMBALI")
        
        self.tree.column("id", width=80, anchor="center")
        self.tree.column("anggota", width=180, anchor="w")
        self.tree.column("buku", width=250, anchor="w")
        self.tree.column("tgl_pinjam", width=130, anchor="center")
        self.tree.column("tgl_kembali", width=130, anchor="center")
        
        self.tree.pack(side="left", fill="both", expand=True)
        
        self.scrollbar = ttk.Scrollbar(self.table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=self.scrollbar.set)
        self.scrollbar.pack(side="right", fill="y")
        
    def load_data(self):
        """Fetch drop-down options and history list from database, updating state."""
        # 1. Load Combobox Anggota
        anggota_list = get_all_anggota()
        self.anggota_values = [f"[{a['id_anggota']}] - {a['nama']}" for a in anggota_list]
        self.combo_anggota.config(values=self.anggota_values)
        if self.anggota_values:
            self.combo_anggota.current(0)
        else:
            self.combo_anggota.set("")
            
        # 2. Load Combobox Buku (stok > 0)
        buku_list = get_available_books()
        self.buku_values = [f"[{b['id_buku']}] - {b['judul']}" for b in buku_list]
        self.combo_buku.config(values=self.buku_values)
        if self.buku_values:
            self.combo_buku.current(0)
        else:
            self.combo_buku.set("")
            
        # 3. Setup default dates
        today_str = datetime.date.today().strftime("%d-%m-%Y")
        return_str = (datetime.date.today() + datetime.timedelta(days=7)).strftime("%d-%m-%Y")
        
        self.entry_tgl_pinjam.delete(0, tk.END)
        self.entry_tgl_pinjam.insert(0, today_str)
        self.entry_tgl_pinjam.config(fg=COLOR_ON_SURFACE)
        
        self.entry_tgl_kembali.delete(0, tk.END)
        self.entry_tgl_kembali.insert(0, return_str)
        self.entry_tgl_kembali.config(fg=COLOR_ON_SURFACE)
        
        # 4. Load history Treeview
        for row in self.tree.get_children():
            self.tree.delete(row)
            
        history = get_peminjaman_history()
        for h in history:
            self.tree.insert("", "end", values=(
                h['id_pinjam'],
                f"[{h['id_anggota']}] {h['nama_anggota']}",
                f"[{h['id_buku']}] {h['judul_buku']}",
                h['tanggal_pinjam'],
                h['tanggal_kembali']
            ))
            
    def handle_pinjam(self):
        """Extract selections and save the transaction."""
        anggota_val = self.combo_anggota.get()
        buku_val = self.combo_buku.get()
        tgl_pinjam = self.entry_tgl_pinjam.get()
        tgl_kembali = self.entry_tgl_kembali.get()
        
        id_anggota = self.parse_id(anggota_val)
        id_buku = self.parse_id(buku_val)
        
        try:
            add_peminjaman(id_buku, id_anggota, tgl_pinjam, tgl_kembali)
            messagebox.showinfo("Sukses", "Transaksi peminjaman berhasil dicatat.")
            self.load_data() # Refresh comboboxes (as stock decreased) and history table
        except ValueError as err:
            messagebox.showerror("Error Validasi", str(err))
        except Exception as err:
            messagebox.showerror("System Error", str(err))
            
    def handle_reset(self):
        """Reset the form input elements to default values."""
        self.load_data()
        
    def parse_id(self, val):
        """Helper to parse numeric IDs from combobox formatted option strings '[id] - title'."""
        if not val:
            return None
        try:
            return int(val.split("]")[0].replace("[", "").strip())
        except Exception:
            return None
