import tkinter as tk
from tkinter import ttk, messagebox
from views.style import *
from database.connection import get_connection

# Import view tabs (we will write these next)
from views.buku import BukuView
from views.anggota import AnggotaView
from views.peminjaman import PeminjamanView

class DashboardLandingView(tk.Frame):
    def __init__(self, parent, controller_callback):
        """
        The main landing view of the dashboard, showing stats, quick actions, 
        and recent activity table.
        """
        super().__init__(parent, bg=COLOR_BACKGROUND)
        self.controller_callback = controller_callback
        
        # Grid Configuration
        self.columnconfigure(0, weight=2) # Left section: Welcome + Stats + Activity
        self.columnconfigure(1, weight=1) # Right section: Quick actions
        self.rowconfigure(0, weight=0)     # Welcome header
        self.rowconfigure(1, weight=0)     # Stats grid
        self.rowconfigure(2, weight=1)     # Activity + Quick link row
        
        # --- 1. Welcome Header ---
        self.header_frame = tk.Frame(self, bg=COLOR_BACKGROUND)
        self.header_frame.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 24))
        
        self.welcome_label = tk.Label(
            self.header_frame, 
            text="Selamat Datang, Admin", 
            font=FONT_DISPLAY_LG, 
            bg=COLOR_BACKGROUND, 
            fg=COLOR_PRIMARY
        )
        self.welcome_label.pack(anchor="w")
        
        self.subwelcome_label = tk.Label(
            self.header_frame, 
            text="Berikut adalah ringkasan aktivitas perpustakaan Pustaka Jaya hari ini.", 
            font=FONT_BODY_MD, 
            bg=COLOR_BACKGROUND, 
            fg=COLOR_ON_SURFACE_VARIANT
        )
        self.subwelcome_label.pack(anchor="w")
        
        # --- 2. Stats Cards Row ---
        self.stats_frame = tk.Frame(self, bg=COLOR_BACKGROUND)
        self.stats_frame.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(0, 24))
        self.stats_frame.columnconfigure((0, 1, 2), weight=1, uniform="equal")
        
        # Stats Data
        self.total_buku = 0
        self.total_anggota = 0
        self.total_pinjam = 0
        self.fetch_stats()
        
        # Card 1: Total Buku
        self.card1 = create_card_frame(self.stats_frame)
        self.card1.grid(row=0, column=0, padx=(0, 12), sticky="nsew")
        self.setup_stat_card(self.card1, "📚", "Total Buku", f"{self.total_buku} Eks.")
        
        # Card 2: Total Anggota
        self.card2 = create_card_frame(self.stats_frame)
        self.card2.grid(row=0, column=1, padx=6, sticky="nsew")
        self.setup_stat_card(self.card2, "👥", "Total Anggota", f"{self.total_anggota} Aktif")
        
        # Card 3: Peminjaman Aktif
        self.card3 = create_card_frame(self.stats_frame)
        self.card3.grid(row=0, column=2, padx=(12, 0), sticky="nsew")
        self.setup_stat_card(self.card3, "🔄", "Peminjaman Aktif", f"{self.total_pinjam} Buku")
        
        # --- 3. Bottom Grid: Activities ---
        # Recent Activities spanning full width
        self.activity_card = create_card_frame(self)
        self.activity_card.grid(row=2, column=0, columnspan=2, sticky="nsew")
        
        self.activity_inner = tk.Frame(self.activity_card, bg=COLOR_SURFACE, padx=16, pady=16)
        self.activity_inner.pack(fill="both", expand=True, padx=2, pady=2)
        
        self.act_title = tk.Label(
            self.activity_inner, 
            text="Aktivitas Terkini", 
            font=FONT_HEADLINE_MD, 
            bg=COLOR_SURFACE, 
            fg=COLOR_ON_SURFACE,
            anchor="w"
        )
        self.act_title.pack(fill="x", pady=(0, 12))
        
        # Recent activity treeview
        self.tree_frame = tk.Frame(self.activity_inner, bg=COLOR_SURFACE)
        self.tree_frame.pack(fill="both", expand=True)
        
        self.tree = ttk.Treeview(
            self.tree_frame, 
            columns=("nama", "buku", "tanggal"), 
            show="headings",
            selectmode="none"
        )
        self.tree.heading("nama", text="NAMA ANGGOTA")
        self.tree.heading("buku", text="JUDUL BUKU")
        self.tree.heading("tanggal", text="TANGGAL PINJAM")
        
        self.tree.column("nama", width=200, anchor="w")
        self.tree.column("buku", width=350, anchor="w")
        self.tree.column("tanggal", width=150, anchor="center")
        
        self.tree.pack(side="left", fill="both", expand=True)
        
        # Scrollbar for tree
        self.scrollbar = ttk.Scrollbar(self.tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=self.scrollbar.set)
        self.scrollbar.pack(side="right", fill="y")
        
        self.load_recent_activities()
        
    def setup_stat_card(self, frame, emoji, title, value):
        """Build statistics layout within a card frame."""
        inner = tk.Frame(frame, bg=COLOR_SURFACE, padx=16, pady=20)
        inner.pack(fill="both", expand=True, padx=2, pady=2)
        
        emoji_lbl = tk.Label(inner, text=emoji, font=("Segoe UI", 24), bg=COLOR_SURFACE)
        emoji_lbl.pack(anchor="w", pady=(0, 4))
        
        title_lbl = tk.Label(inner, text=title, font=FONT_LABEL_XS, bg=COLOR_SURFACE, fg=COLOR_ON_SURFACE_VARIANT)
        title_lbl.pack(anchor="w")
        
        val_lbl = tk.Label(inner, text=value, font=FONT_DISPLAY_LG, bg=COLOR_SURFACE, fg=COLOR_PRIMARY)
        val_lbl.pack(anchor="w", pady=(4, 0))
        
    def fetch_stats(self):
        """Query count/sums from the database for display metrics."""
        try:
            conn = get_connection()
            cursor = conn.cursor()
            
            # Total Buku copies
            cursor.execute("SELECT SUM(stok) FROM buku")
            result = cursor.fetchone()[0]
            self.total_buku = result if result is not None else 0
            
            # Total Anggota
            cursor.execute("SELECT COUNT(*) FROM anggota")
            self.total_anggota = cursor.fetchone()[0]
            
            # Peminjaman Aktif (not returned or just all transactions since return status is date based)
            cursor.execute("SELECT COUNT(*) FROM peminjaman")
            self.total_pinjam = cursor.fetchone()[0]
            
            conn.close()
        except Exception:
            pass # fallback to 0
            
    def load_recent_activities(self):
        """Populate treeview with the latest 5 database loan records."""
        # Clear items
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                """
                SELECT a.nama, b.judul, p.tanggal_pinjam 
                FROM peminjaman p 
                JOIN buku b ON p.id_buku = b.id_buku 
                JOIN anggota a ON p.id_anggota = a.id_anggota 
                ORDER BY p.id_pinjam DESC 
                LIMIT 5
                """
            )
            rows = cursor.fetchall()
            conn.close()
            
            for row in rows:
                self.tree.insert("", "end", values=(row['nama'], row['judul'], row['tanggal_pinjam']))
        except Exception:
            pass
            
    def refresh(self):
        """Reload statistics and activities lists."""
        self.fetch_stats()
        self.load_recent_activities()


class DashboardWindow:
    def __init__(self, on_logout_callback):
        """
        Dashboard portal view containing side navigation sidebar, top navbar, 
        and frame content switches.
        """
        self.on_logout_callback = on_logout_callback
        
        self.root = tk.Tk()
        self.root.title("Pustaka Jaya - Dashboard")
        self.root.configure(bg=COLOR_BACKGROUND)
        self.root.state("zoomed") # Open maximized
        
        # Apply style configuration
        apply_global_ttk_styles()
        
        # Main structure frames
        self.setup_sidebar()
        self.setup_topbar()
        
        # Content frame container
        self.content_container = tk.Frame(self.root, bg=COLOR_BACKGROUND, padx=30, pady=30)
        self.content_container.pack(side="right", fill="both", expand=True)
        
        # Dictionary to store cached frame views
        self.views = {}
        
        # Initialize default view
        self.switch_tab("Dashboard")
        
    def setup_sidebar(self):
        """Construct sidebar frame with design systems styling."""
        self.sidebar = tk.Frame(self.root, bg=COLOR_PRIMARY, width=240)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False) # Keep width fixed
        
        # Header Branding
        self.brand_frame = tk.Frame(self.sidebar, bg=COLOR_PRIMARY, padx=20, pady=24)
        self.brand_frame.pack(fill="x")
        
        # Book Emoji logo
        self.logo_lbl = tk.Label(
            self.brand_frame, 
            text="📖", 
            font=("Segoe UI", 24), 
            bg=COLOR_PRIMARY, 
            fg=COLOR_ON_PRIMARY
        )
        self.logo_lbl.pack(side="left", padx=(0, 10))
        
        self.brand_title_frame = tk.Frame(self.brand_frame, bg=COLOR_PRIMARY)
        self.brand_title_frame.pack(side="left")
        
        self.brand_title = tk.Label(
            self.brand_title_frame, 
            text="Pustaka Jaya", 
            font=FONT_HEADLINE_MD, 
            bg=COLOR_PRIMARY, 
            fg=COLOR_ON_PRIMARY
        )
        self.brand_title.pack(anchor="w")
        
        self.brand_subtitle = tk.Label(
            self.brand_title_frame, 
            text="Admin Panel", 
            font=FONT_BODY_SM, 
            bg=COLOR_PRIMARY, 
            fg="#94a3b8"
        )
        self.brand_subtitle.pack(anchor="w")
        
        # Sidebar Menu Items
        self.menu_frame = tk.Frame(self.sidebar, bg=COLOR_PRIMARY, padx=12, pady=16)
        self.menu_frame.pack(fill="both", expand=True)
        
        self.nav_buttons = {}
        self.nav_items = [
            ("Dashboard", "🏠"),
            ("Buku", "📚"),
            ("Anggota", "👥"),
            ("Peminjaman", "🔄")
        ]
        
        for name, icon in self.nav_items:
            btn = self.create_nav_button(name, icon)
            btn.pack(fill="x", pady=4)
            self.nav_buttons[name] = btn
            
        # Bottom logout button
        self.logout_btn = tk.Button(
            self.sidebar,
            text="🚪  Logout",
            command=self.handle_logout,
            bg=COLOR_PRIMARY,
            fg="#94a3b8",
            activebackground="#1e293b",
            activeforeground=COLOR_ON_PRIMARY,
            font=FONT_TITLE_SM,
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=20,
            pady=16,
            anchor="w"
        )
        self.logout_btn.pack(side="bottom", fill="x")
        
    def create_nav_button(self, name, icon):
        """Create styled nav buttons with binding hover events."""
        btn = tk.Button(
            self.menu_frame,
            text=f"{icon}  {name}",
            command=lambda n=name: self.switch_tab(n),
            bg=COLOR_PRIMARY,
            fg="#94a3b8",
            activebackground="#1e293b",
            activeforeground=COLOR_ON_PRIMARY,
            font=FONT_TITLE_SM,
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=16,
            pady=12,
            anchor="w"
        )
        return btn

    def setup_topbar(self):
        """Construct top toolbar navigation with admin profiles metadata."""
        self.topbar = tk.Frame(self.root, bg=COLOR_SURFACE, height=64, highlightthickness=1, highlightbackground=COLOR_OUTLINE_VARIANT)
        self.topbar.pack(side="top", fill="x")
        self.topbar.pack_propagate(False)
        
        # Current section title
        self.section_title_lbl = tk.Label(
            self.topbar, 
            text="Dashboard", 
            font=FONT_HEADLINE_MD, 
            bg=COLOR_SURFACE, 
            fg=COLOR_ON_SURFACE
        )
        self.section_title_lbl.pack(side="left", padx=24, pady=16)
        
        # User profile on the right side
        self.profile_frame = tk.Frame(self.topbar, bg=COLOR_SURFACE)
        self.profile_frame.pack(side="right", padx=24, pady=12)
        
        self.profile_img_lbl = tk.Label(
            self.profile_frame, 
            text="👤", 
            font=("Segoe UI", 18), 
            bg=COLOR_SURFACE, 
            fg=COLOR_PRIMARY
        )
        self.profile_img_lbl.pack(side="right", padx=(8, 0))
        
        self.profile_details = tk.Frame(self.profile_frame, bg=COLOR_SURFACE)
        self.profile_details.pack(side="right")
        
        self.profile_name = tk.Label(
            self.profile_details, 
            text="Admin Pustaka", 
            font=FONT_TITLE_SM, 
            bg=COLOR_SURFACE, 
            fg=COLOR_ON_SURFACE
        )
        self.profile_name.pack(anchor="e")
        
        self.profile_role = tk.Label(
            self.profile_details, 
            text="Super Admin", 
            font=FONT_BODY_SM, 
            bg=COLOR_SURFACE, 
            fg=COLOR_ON_SURFACE_VARIANT
        )
        self.profile_role.pack(anchor="e")

    def switch_tab(self, tab_name):
        """Load and display the selected module view frame, caching instances."""
        # Update title text
        if hasattr(self, 'section_title_lbl'):
            self.section_title_lbl.config(text=f"Manajemen {tab_name}" if tab_name != "Dashboard" else "Dashboard")
            
        # Update sidebar active states colors
        for name, btn in self.nav_buttons.items():
            if name == tab_name:
                btn.config(bg="#1e293b", fg=COLOR_ON_PRIMARY)
            else:
                btn.config(bg=COLOR_PRIMARY, fg="#94a3b8")
                
        # Unpack active views
        for view in self.views.values():
            view.pack_forget()
            
        # Load or create view frame
        if tab_name == "Dashboard":
            if "Dashboard" not in self.views:
                self.views["Dashboard"] = DashboardLandingView(self.content_container, self.switch_tab)
            else:
                self.views["Dashboard"].refresh() # refresh metrics on view raise
            self.views["Dashboard"].pack(fill="both", expand=True)
            
        elif tab_name == "Buku":
            if "Buku" not in self.views:
                self.views["Buku"] = BukuView(self.content_container)
            else:
                self.views["Buku"].load_data()
            self.views["Buku"].pack(fill="both", expand=True)
            
        elif tab_name == "Anggota":
            if "Anggota" not in self.views:
                self.views["Anggota"] = AnggotaView(self.content_container)
            else:
                self.views["Anggota"].load_data()
            self.views["Anggota"].pack(fill="both", expand=True)
            
        elif tab_name == "Peminjaman":
            if "Peminjaman" not in self.views:
                self.views["Peminjaman"] = PeminjamanView(self.content_container)
            else:
                self.views["Peminjaman"].load_data()
            self.views["Peminjaman"].pack(fill="both", expand=True)

    def handle_logout(self):
        """Confirm logout dialog and invoke main bootstrap controller logic."""
        if messagebox.askyesno("Konfirmasi Logout", "Apakah Anda yakin ingin keluar dari sistem?"):
            self.root.destroy()
            self.on_logout_callback()

    def run(self):
        """Run the main loop of the window."""
        self.root.mainloop()
