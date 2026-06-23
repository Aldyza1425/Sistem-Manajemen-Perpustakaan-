import tkinter as tk
from tkinter import ttk, messagebox
from views.style import *
from controllers.anggota import (
    add_anggota, edit_anggota, delete_anggota, get_all_anggota, search_anggota
)

class AnggotaView(tk.Frame):
    def __init__(self, parent):
        """
        Member management module view frame.
        Includes a 2-column layout (Form and Treeview table list).
        """
        super().__init__(parent, bg=COLOR_BACKGROUND)
        
        # Configure Grid
        self.columnconfigure(0, weight=1) # Col 0: Form
        self.columnconfigure(1, weight=2) # Col 1: Table List
        self.rowconfigure(0, weight=1)
        
        self.selected_member_id = None
        
        # --- Column 0: Input Form ---
        self.form_card = create_card_frame(self)
        self.form_card.grid(row=0, column=0, padx=(0, 12), pady=0, sticky="nsew")
        
        self.form_inner = tk.Frame(self.form_card, bg=COLOR_SURFACE, padx=20, pady=20)
        self.form_inner.pack(fill="both", expand=True, padx=2, pady=2)
        
        self.form_title = tk.Label(
            self.form_inner, 
            text="Form Data Anggota", 
            font=FONT_HEADLINE_MD, 
            bg=COLOR_SURFACE, 
            fg=COLOR_PRIMARY,
            anchor="w"
        )
        self.form_title.pack(fill="x", pady=(0, 16))
        
        # Input: Nama
        self.lbl_nama = tk.Label(self.form_inner, text="NAMA ANGGOTA", font=FONT_LABEL_XS, bg=COLOR_SURFACE, fg=COLOR_ON_SURFACE_VARIANT, anchor="w")
        self.lbl_nama.pack(fill="x", pady=(8, 2))
        self.border_nama, self.entry_nama = create_styled_entry(self.form_inner, placeholder="Nama lengkap anggota")
        self.border_nama.pack(fill="x")
        
        # Input: Alamat
        self.lbl_alamat = tk.Label(self.form_inner, text="ALAMAT", font=FONT_LABEL_XS, bg=COLOR_SURFACE, fg=COLOR_ON_SURFACE_VARIANT, anchor="w")
        self.lbl_alamat.pack(fill="x", pady=(12, 2))
        self.border_alamat, self.entry_alamat = create_styled_entry(self.form_inner, placeholder="Alamat tinggal")
        self.border_alamat.pack(fill="x")
        
        # Input: Telepon
        self.lbl_telepon = tk.Label(self.form_inner, text="NOMOR TELEPON", font=FONT_LABEL_XS, bg=COLOR_SURFACE, fg=COLOR_ON_SURFACE_VARIANT, anchor="w")
        self.lbl_telepon.pack(fill="x", pady=(12, 2))
        self.border_telepon, self.entry_telepon = create_styled_entry(self.form_inner, placeholder="Contoh: 0812xxxxxxxx")
        self.border_telepon.pack(fill="x")
        
        # Action Buttons for Form
        self.btn_frame = tk.Frame(self.form_inner, bg=COLOR_SURFACE)
        self.btn_frame.pack(fill="x", pady=(24, 0))
        self.btn_frame.columnconfigure((0, 1), weight=1)
        
        self.btn_tambah = create_styled_button(self.btn_frame, text="➕ Tambah", command=self.handle_add, style="primary")
        self.btn_tambah.grid(row=0, column=0, sticky="ew", padx=(0, 6))
        
        self.btn_edit = create_styled_button(self.btn_frame, text="✏️ Edit", command=self.handle_edit, style="secondary")
        self.btn_edit.grid(row=0, column=1, sticky="ew", padx=(6, 0))
        
        self.btn_hapus = create_styled_button(self.form_inner, text="🗑️ Hapus Anggota Terpilih", command=self.handle_delete, style="danger")
        self.btn_hapus.pack(fill="x", pady=(12, 0))
        
        # --- Column 1: Table List Card ---
        self.list_card = create_card_frame(self)
        self.list_card.grid(row=0, column=1, padx=(12, 0), pady=0, sticky="nsew")
        
        self.list_inner = tk.Frame(self.list_card, bg=COLOR_SURFACE, padx=20, pady=20)
        self.list_inner.pack(fill="both", expand=True, padx=2, pady=2)
        
        # Search panel
        self.search_frame = tk.Frame(self.list_inner, bg=COLOR_SURFACE)
        self.search_frame.pack(fill="x", pady=(0, 16))
        
        self.border_cari, self.entry_cari = create_styled_entry(self.search_frame, placeholder="Cari nama atau telepon...")
        self.border_cari.pack(side="left", fill="x", expand=True, padx=(0, 8))
        
        self.btn_cari = create_styled_button(self.search_frame, text="🔍 Cari", command=self.handle_search, style="primary")
        self.btn_cari.pack(side="left", padx=4)
        
        self.btn_reset = create_styled_button(self.search_frame, text="🔄 Reset", command=self.handle_reset, style="secondary")
        self.btn_reset.pack(side="left", padx=(4, 0))
        
        # Table Container
        self.table_frame = tk.Frame(self.list_inner, bg=COLOR_SURFACE)
        self.table_frame.pack(fill="both", expand=True)
        
        # Treeview Tree List
        self.tree = ttk.Treeview(
            self.table_frame,
            columns=("id", "nama", "alamat", "telepon"),
            show="headings"
        )
        self.tree.heading("id", text="ID")
        self.tree.heading("nama", text="NAMA ANGGOTA")
        self.tree.heading("alamat", text="ALAMAT")
        self.tree.heading("telepon", text="TELEPON")
        
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("nama", width=180, anchor="w")
        self.tree.column("alamat", width=220, anchor="w")
        self.tree.column("telepon", width=120, anchor="w")
        
        self.tree.pack(side="left", fill="both", expand=True)
        
        self.scrollbar = ttk.Scrollbar(self.table_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=self.scrollbar.set)
        self.scrollbar.pack(side="right", fill="y")
        
        # Bind row selection
        self.tree.bind("<<TreeviewSelect>>", self.on_row_select)
        
        # Initial Load
        self.load_data()
        
    def load_data(self):
        """Fetch records from database and display them inside Treeview."""
        # Clear existing data
        for row in self.tree.get_children():
            self.tree.delete(row)
            
        rows = get_all_anggota()
        for r in rows:
            self.tree.insert("", "end", values=(r['id_anggota'], r['nama'], r['alamat'], r['telepon']))
            
    def on_row_select(self, event):
        """Populate form inputs automatically with the selected member data."""
        selected_item = self.tree.selection()
        if not selected_item:
            return
            
        # Get data from columns
        values = self.tree.item(selected_item[0], "values")
        self.selected_member_id = values[0]
        
        # Clear and insert values to entry inputs
        self.entry_nama.config(fg=COLOR_ON_SURFACE)
        self.entry_nama.delete(0, tk.END)
        self.entry_nama.insert(0, values[1])
        
        self.entry_alamat.config(fg=COLOR_ON_SURFACE)
        self.entry_alamat.delete(0, tk.END)
        self.entry_alamat.insert(0, values[2])
        
        self.entry_telepon.config(fg=COLOR_ON_SURFACE)
        self.entry_telepon.delete(0, tk.END)
        self.entry_telepon.insert(0, values[3])
        
    def handle_add(self):
        """Extract input variables and call add controller."""
        nama = self.entry_nama.get()
        alamat = self.entry_alamat.get()
        telepon = self.entry_telepon.get()
        
        # Filter placeholders
        if self.entry_nama.cget("fg") == COLOR_OUTLINE: nama = ""
        if self.entry_alamat.cget("fg") == COLOR_OUTLINE: alamat = ""
        if self.entry_telepon.cget("fg") == COLOR_OUTLINE: telepon = ""
        
        try:
            add_anggota(nama, alamat, telepon)
            messagebox.showinfo("Sukses", "Anggota baru berhasil ditambahkan.")
            self.handle_reset()
        except ValueError as err:
            messagebox.showerror("Error Validasi", str(err))
            
    def handle_edit(self):
        """Extract input variables and call edit controller for selected member."""
        if not self.selected_member_id:
            messagebox.showwarning("Peringatan", "Pilih anggota dari tabel terlebih dahulu untuk diedit.")
            return
            
        nama = self.entry_nama.get()
        alamat = self.entry_alamat.get()
        telepon = self.entry_telepon.get()
        
        # Filter placeholders
        if self.entry_nama.cget("fg") == COLOR_OUTLINE: nama = ""
        if self.entry_alamat.cget("fg") == COLOR_OUTLINE: alamat = ""
        if self.entry_telepon.cget("fg") == COLOR_OUTLINE: telepon = ""
        
        try:
            edit_anggota(self.selected_member_id, nama, alamat, telepon)
            messagebox.showinfo("Sukses", "Data anggota berhasil diperbarui.")
            self.handle_reset()
        except ValueError as err:
            messagebox.showerror("Error Validasi", str(err))
            
    def handle_delete(self):
        """Delete selected member database record after confirmation dialog."""
        if not self.selected_member_id:
            messagebox.showwarning("Peringatan", "Pilih anggota dari tabel terlebih dahulu untuk dihapus.")
            return
            
        if messagebox.askyesno("Konfirmasi Hapus", "Apakah Anda yakin ingin menghapus anggota ini?"):
            delete_anggota(self.selected_member_id)
            messagebox.showinfo("Sukses", "Anggota berhasil dihapus.")
            self.handle_reset()
            
    def handle_search(self):
        """Query search controller and reload treeview results."""
        query = self.entry_cari.get()
        if self.entry_cari.cget("fg") == COLOR_OUTLINE:
            query = ""
            
        # Clear list
        for row in self.tree.get_children():
            self.tree.delete(row)
            
        rows = search_anggota(query)
        for r in rows:
            self.tree.insert("", "end", values=(r['id_anggota'], r['nama'], r['alamat'], r['telepon']))
            
    def handle_reset(self):
        """Reset inputs state and reload Treeview contents."""
        self.selected_member_id = None
        self.tree.selection_remove(self.tree.selection())
        
        # Reset entry values with placeholders
        self.entry_nama.delete(0, tk.END)
        self.entry_nama.insert(0, "Nama lengkap anggota")
        self.entry_nama.config(fg=COLOR_OUTLINE)
        
        self.entry_alamat.delete(0, tk.END)
        self.entry_alamat.insert(0, "Alamat tinggal")
        self.entry_alamat.config(fg=COLOR_OUTLINE)
        
        self.entry_telepon.delete(0, tk.END)
        self.entry_telepon.insert(0, "Contoh: 0812xxxxxxxx")
        self.entry_telepon.config(fg=COLOR_OUTLINE)
        
        self.entry_cari.delete(0, tk.END)
        self.entry_cari.insert(0, "Cari nama atau telepon...")
        self.entry_cari.config(fg=COLOR_OUTLINE)
        
        # Reload table
        self.load_data()
