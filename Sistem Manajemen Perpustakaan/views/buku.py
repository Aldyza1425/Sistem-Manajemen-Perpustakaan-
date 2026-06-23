import tkinter as tk
from tkinter import ttk, messagebox
from views.style import *
from controllers.buku import (
    add_buku, edit_buku, delete_buku, get_all_buku, search_buku
)

class BukuView(tk.Frame):
    def __init__(self, parent):
        """
        Book management module view frame.
        Includes a 2-column layout (Form and Treeview table list).
        """
        super().__init__(parent, bg=COLOR_BACKGROUND)
        
        # Configure Grid
        self.columnconfigure(0, weight=1) # Col 0: Form
        self.columnconfigure(1, weight=2) # Col 1: Table List
        self.rowconfigure(0, weight=1)
        
        self.selected_book_id = None
        
        # --- Column 0: Input Form ---
        self.form_card = create_card_frame(self)
        self.form_card.grid(row=0, column=0, padx=(0, 12), pady=0, sticky="nsew")
        
        self.form_inner = tk.Frame(self.form_card, bg=COLOR_SURFACE, padx=20, pady=20)
        self.form_inner.pack(fill="both", expand=True, padx=2, pady=2)
        
        self.form_title = tk.Label(
            self.form_inner, 
            text="Form Data Buku", 
            font=FONT_HEADLINE_MD, 
            bg=COLOR_SURFACE, 
            fg=COLOR_PRIMARY,
            anchor="w"
        )
        self.form_title.pack(fill="x", pady=(0, 16))
        
        # Input: Judul Buku
        self.lbl_judul = tk.Label(self.form_inner, text="JUDUL BUKU", font=FONT_LABEL_XS, bg=COLOR_SURFACE, fg=COLOR_ON_SURFACE_VARIANT, anchor="w")
        self.lbl_judul.pack(fill="x", pady=(8, 2))
        self.border_judul, self.entry_judul = create_styled_entry(self.form_inner, placeholder="Masukkan judul buku")
        self.border_judul.pack(fill="x")
        
        # Input: Penulis
        self.lbl_penulis = tk.Label(self.form_inner, text="PENULIS", font=FONT_LABEL_XS, bg=COLOR_SURFACE, fg=COLOR_ON_SURFACE_VARIANT, anchor="w")
        self.lbl_penulis.pack(fill="x", pady=(12, 2))
        self.border_penulis, self.entry_penulis = create_styled_entry(self.form_inner, placeholder="Nama penulis")
        self.border_penulis.pack(fill="x")
        
        # Input: Tahun Terbit
        self.lbl_tahun = tk.Label(self.form_inner, text="TAHUN TERBIT", font=FONT_LABEL_XS, bg=COLOR_SURFACE, fg=COLOR_ON_SURFACE_VARIANT, anchor="w")
        self.lbl_tahun.pack(fill="x", pady=(12, 2))
        self.border_tahun, self.entry_tahun = create_styled_entry(self.form_inner, placeholder="Contoh: 2023")
        self.border_tahun.pack(fill="x")
        
        # Input: Stok
        self.lbl_stok = tk.Label(self.form_inner, text="JUMLAH STOK", font=FONT_LABEL_XS, bg=COLOR_SURFACE, fg=COLOR_ON_SURFACE_VARIANT, anchor="w")
        self.lbl_stok.pack(fill="x", pady=(12, 2))
        self.border_stok, self.entry_stok = create_styled_entry(self.form_inner, placeholder="0")
        self.border_stok.pack(fill="x")
        
        # Action Buttons for Form
        self.btn_frame = tk.Frame(self.form_inner, bg=COLOR_SURFACE)
        self.btn_frame.pack(fill="x", pady=(24, 0))
        self.btn_frame.columnconfigure((0, 1), weight=1)
        
        self.btn_tambah = create_styled_button(self.btn_frame, text="➕ Tambah", command=self.handle_add, style="primary")
        self.btn_tambah.grid(row=0, column=0, sticky="ew", padx=(0, 6))
        
        self.btn_edit = create_styled_button(self.btn_frame, text="✏️ Edit", command=self.handle_edit, style="secondary")
        self.btn_edit.grid(row=0, column=1, sticky="ew", padx=(6, 0))
        
        self.btn_hapus = create_styled_button(self.form_inner, text="🗑️ Hapus Buku Terpilih", command=self.handle_delete, style="danger")
        self.btn_hapus.pack(fill="x", pady=(12, 0))
        
        # --- Column 1: Table List Card ---
        self.list_card = create_card_frame(self)
        self.list_card.grid(row=0, column=1, padx=(12, 0), pady=0, sticky="nsew")
        
        self.list_inner = tk.Frame(self.list_card, bg=COLOR_SURFACE, padx=20, pady=20)
        self.list_inner.pack(fill="both", expand=True, padx=2, pady=2)
        
        # Search panel
        self.search_frame = tk.Frame(self.list_inner, bg=COLOR_SURFACE)
        self.search_frame.pack(fill="x", pady=(0, 16))
        
        self.border_cari, self.entry_cari = create_styled_entry(self.search_frame, placeholder="Cari buku atau penulis...")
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
            columns=("id", "judul", "penulis", "tahun", "stok"),
            show="headings"
        )
        self.tree.heading("id", text="ID")
        self.tree.heading("judul", text="JUDUL BUKU")
        self.tree.heading("penulis", text="PENULIS")
        self.tree.heading("tahun", text="TAHUN")
        self.tree.heading("stok", text="STOK")
        
        self.tree.column("id", width=50, anchor="center")
        self.tree.column("judul", width=200, anchor="w")
        self.tree.column("penulis", width=140, anchor="w")
        self.tree.column("tahun", width=60, anchor="center")
        self.tree.column("stok", width=60, anchor="center")
        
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
            
        rows = get_all_buku()
        for r in rows:
            self.tree.insert("", "end", values=(r['id_buku'], r['judul'], r['penulis'], r['tahun'], r['stok']))
            
    def on_row_select(self, event):
        """Populate form inputs automatically with the selected book data."""
        selected_item = self.tree.selection()
        if not selected_item:
            return
            
        # Get data from columns
        values = self.tree.item(selected_item[0], "values")
        self.selected_book_id = values[0]
        
        # Clear and insert values to entry inputs
        # We need to temporarily force the foreground color to active if it was placeholder
        self.entry_judul.config(fg=COLOR_ON_SURFACE)
        self.entry_judul.delete(0, tk.END)
        self.entry_judul.insert(0, values[1])
        
        self.entry_penulis.config(fg=COLOR_ON_SURFACE)
        self.entry_penulis.delete(0, tk.END)
        self.entry_penulis.insert(0, values[2])
        
        self.entry_tahun.config(fg=COLOR_ON_SURFACE)
        self.entry_tahun.delete(0, tk.END)
        self.entry_tahun.insert(0, values[3])
        
        self.entry_stok.config(fg=COLOR_ON_SURFACE)
        self.entry_stok.delete(0, tk.END)
        self.entry_stok.insert(0, values[4])
        
    def handle_add(self):
        """Extract input variables and call add controller."""
        judul = self.entry_judul.get()
        penulis = self.entry_penulis.get()
        tahun = self.entry_tahun.get()
        stok = self.entry_stok.get()
        
        # Filter out placeholders
        if self.entry_judul.cget("fg") == COLOR_OUTLINE: judul = ""
        if self.entry_penulis.cget("fg") == COLOR_OUTLINE: penulis = ""
        if self.entry_tahun.cget("fg") == COLOR_OUTLINE: tahun = ""
        if self.entry_stok.cget("fg") == COLOR_OUTLINE: stok = ""
        
        try:
            add_buku(judul, penulis, tahun, stok)
            messagebox.showinfo("Sukses", "Buku baru berhasil ditambahkan.")
            self.handle_reset()
        except ValueError as err:
            messagebox.showerror("Error Validasi", str(err))
            
    def handle_edit(self):
        """Extract input variables and call edit controller for selected book."""
        if not self.selected_book_id:
            messagebox.showwarning("Peringatan", "Pilih buku dari tabel terlebih dahulu untuk diedit.")
            return
            
        judul = self.entry_judul.get()
        penulis = self.entry_penulis.get()
        tahun = self.entry_tahun.get()
        stok = self.entry_stok.get()
        
        # Filter placeholders
        if self.entry_judul.cget("fg") == COLOR_OUTLINE: judul = ""
        if self.entry_penulis.cget("fg") == COLOR_OUTLINE: penulis = ""
        if self.entry_tahun.cget("fg") == COLOR_OUTLINE: tahun = ""
        if self.entry_stok.cget("fg") == COLOR_OUTLINE: stok = ""
        
        try:
            edit_buku(self.selected_book_id, judul, penulis, tahun, stok)
            messagebox.showinfo("Sukses", "Data buku berhasil diperbarui.")
            self.handle_reset()
        except ValueError as err:
            messagebox.showerror("Error Validasi", str(err))
            
    def handle_delete(self):
        """Delete selected book database record after confirmation dialog."""
        if not self.selected_book_id:
            messagebox.showwarning("Peringatan", "Pilih buku dari tabel terlebih dahulu untuk dihapus.")
            return
            
        if messagebox.askyesno("Konfirmasi Hapus", "Apakah Anda yakin ingin menghapus buku ini?"):
            delete_buku(self.selected_book_id)
            messagebox.showinfo("Sukses", "Buku berhasil dihapus.")
            self.handle_reset()
            
    def handle_search(self):
        """Query search controller and reload treeview results."""
        query = self.entry_cari.get()
        if self.entry_cari.cget("fg") == COLOR_OUTLINE:
            query = ""
            
        # Clear list
        for row in self.tree.get_children():
            self.tree.delete(row)
            
        rows = search_buku(query)
        for r in rows:
            self.tree.insert("", "end", values=(r['id_buku'], r['judul'], r['penulis'], r['tahun'], r['stok']))
            
    def handle_reset(self):
        """Reset inputs state and reload Treeview contents."""
        self.selected_book_id = None
        self.tree.selection_remove(self.tree.selection())
        
        # Reset entry values with placeholders
        self.entry_judul.delete(0, tk.END)
        self.entry_judul.insert(0, "Masukkan judul buku")
        self.entry_judul.config(fg=COLOR_OUTLINE)
        
        self.entry_penulis.delete(0, tk.END)
        self.entry_penulis.insert(0, "Nama penulis")
        self.entry_penulis.config(fg=COLOR_OUTLINE)
        
        self.entry_tahun.delete(0, tk.END)
        self.entry_tahun.insert(0, "Contoh: 2023")
        self.entry_tahun.config(fg=COLOR_OUTLINE)
        
        self.entry_stok.delete(0, tk.END)
        self.entry_stok.insert(0, "0")
        self.entry_stok.config(fg=COLOR_OUTLINE)
        
        self.entry_cari.delete(0, tk.END)
        self.entry_cari.insert(0, "Cari buku atau penulis...")
        self.entry_cari.config(fg=COLOR_OUTLINE)
        
        # Reload table
        self.load_data()
