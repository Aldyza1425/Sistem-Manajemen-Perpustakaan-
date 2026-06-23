import tkinter as tk
from tkinter import messagebox
from views.style import *
from controllers.auth import verify_login

class LoginWindow:
    def __init__(self, on_login_success):
        """
        Initialize the login window.
        on_login_success is a callback function executed on successful login.
        """
        self.on_login_success = on_login_success
        
        self.root = tk.Tk()
        self.root.title("Pustaka Jaya - Login")
        self.root.configure(bg=COLOR_BACKGROUND)
        
        # Disable resizing for fixed modern look
        self.root.resizable(False, False)
        
        # Center the window on screen
        window_width = 420
        window_height = 560
        screen_width = self.root.winfo_screenwidth()
        screen_height = self.root.winfo_screenheight()
        position_top = int(screen_height / 2 - window_height / 2)
        position_right = int(screen_width / 2 - window_width / 2)
        self.root.geometry(f"{window_width}x{window_height}+{position_right}+{position_top}")
        
        # Container frame
        self.main_container = tk.Frame(self.root, bg=COLOR_BACKGROUND, padx=30, pady=40)
        self.main_container.pack(fill="both", expand=True)
        
        # Card Body
        self.card = create_card_frame(self.main_container)
        self.card.pack(fill="both", expand=True)
        
        self.card_inner = tk.Frame(self.card, bg=COLOR_SURFACE, padx=24, pady=32)
        self.card_inner.pack(fill="both", expand=True, padx=2, pady=2)
        
        # App Logo & Branding
        self.logo_label = tk.Label(
            self.card_inner, 
            text="📖", 
            font=("Segoe UI", 36), 
            bg=COLOR_SURFACE, 
            fg=COLOR_PRIMARY
        )
        self.logo_label.pack(pady=(0, 8))
        
        self.title_label = tk.Label(
            self.card_inner, 
            text="Pustaka Jaya Login", 
            font=FONT_DISPLAY_LG, 
            bg=COLOR_SURFACE, 
            fg=COLOR_PRIMARY
        )
        self.title_label.pack()
        
        self.subtitle_label = tk.Label(
            self.card_inner, 
            text="Sistem Manajemen Perpustakaan Terpadu", 
            font=FONT_BODY_SM, 
            bg=COLOR_SURFACE, 
            fg=COLOR_ON_SURFACE_VARIANT
        )
        self.subtitle_label.pack(pady=(0, 24))
        
        # Form Container
        self.form_frame = tk.Frame(self.card_inner, bg=COLOR_SURFACE)
        self.form_frame.pack(fill="x", expand=True)
        
        # Username Input
        self.username_label = tk.Label(
            self.form_frame, 
            text="USERNAME", 
            font=FONT_LABEL_XS, 
            bg=COLOR_SURFACE, 
            fg=COLOR_ON_SURFACE_VARIANT,
            anchor="w"
        )
        self.username_label.pack(fill="x", pady=(0, 4))
        
        self.username_border, self.username_entry = create_styled_entry(
            self.form_frame, 
            placeholder="admin"
        )
        self.username_border.pack(fill="x", pady=(0, 16))
        
        # Password Input
        self.password_label = tk.Label(
            self.form_frame, 
            text="PASSWORD", 
            font=FONT_LABEL_XS, 
            bg=COLOR_SURFACE, 
            fg=COLOR_ON_SURFACE_VARIANT,
            anchor="w"
        )
        self.password_label.pack(fill="x", pady=(0, 4))
        
        # We need a custom password entry block with show/hide toggle inside a rounded canvas
        self.password_canvas = tk.Canvas(self.form_frame, bg=COLOR_SURFACE, bd=0, highlightthickness=0, height=36)
        self.password_canvas.pack(fill="x", pady=(0, 24))
        
        self.password_entry = tk.Entry(
            self.password_canvas,
            bg=COLOR_SURFACE,
            fg=COLOR_ON_SURFACE,
            insertbackground=COLOR_ON_SURFACE,
            font=FONT_BODY_MD,
            show="*",
            relief="flat",
            bd=0
        )
        
        # Show/Hide Toggle Button inside Password field
        self.show_password = False
        self.toggle_btn = tk.Button(
            self.password_canvas,
            text="👁",
            command=self.toggle_password_visibility,
            bg=COLOR_SURFACE,
            fg=COLOR_OUTLINE,
            activebackground=COLOR_SURFACE,
            activeforeground=COLOR_PRIMARY,
            bd=0,
            relief="flat",
            font=("Segoe UI", 10),
            cursor="hand2"
        )
        
        is_pwd_focused = False
        is_pwd_hovered = False
        
        def draw_pwd_border(event=None):
            self.password_canvas.delete("border")
            w = self.password_canvas.winfo_width()
            h = self.password_canvas.winfo_height()
            if w <= 1 or h <= 1:
                w, h = 200, 36
                
            color = COLOR_OUTLINE_VARIANT
            if is_pwd_focused:
                color = COLOR_PRIMARY
            elif is_pwd_hovered:
                color = COLOR_SECONDARY
                
            draw_rounded_rect(self.password_canvas, 1, 1, w-1, h-1, radius=6, fill=COLOR_SURFACE, outline=color, width=1, tags="border")
            self.password_canvas.tag_raise("window_entry")
            self.password_canvas.tag_raise("window_btn")
            
        entry_id = self.password_canvas.create_window(0, 0, window=self.password_entry, anchor="w", tags="window_entry")
        btn_id = self.password_canvas.create_window(0, 0, window=self.toggle_btn, anchor="e", tags="window_btn")
        
        def on_pwd_resize(event):
            w = event.width
            h = event.height
            self.password_canvas.itemconfig(entry_id, width=w-44, height=h-12)
            self.password_canvas.coords(entry_id, 8, h/2)
            
            self.password_canvas.itemconfig(btn_id, width=28, height=h-12)
            self.password_canvas.coords(btn_id, w-8, h/2)
            draw_pwd_border()
            
        def on_pwd_focus_in(e):
            nonlocal is_pwd_focused
            is_pwd_focused = True
            draw_pwd_border()
            
        def on_pwd_focus_out(e):
            nonlocal is_pwd_focused
            is_pwd_focused = False
            draw_pwd_border()
            
        def on_pwd_hover_enter(e):
            nonlocal is_pwd_hovered
            is_pwd_hovered = True
            draw_pwd_border()
            
        def on_pwd_hover_leave(e):
            nonlocal is_pwd_hovered
            is_pwd_hovered = False
            draw_pwd_border()
            
        self.password_canvas.bind("<Configure>", on_pwd_resize)
        self.password_entry.bind("<FocusIn>", on_pwd_focus_in)
        self.password_entry.bind("<FocusOut>", on_pwd_focus_out)
        self.password_entry.bind("<Enter>", on_pwd_hover_enter)
        self.password_entry.bind("<Leave>", on_pwd_hover_leave)
        self.password_canvas.bind("<Enter>", on_pwd_hover_enter)
        self.password_canvas.bind("<Leave>", on_pwd_hover_leave)
        
        # Submit Button
        self.submit_btn = create_styled_button(
            self.card_inner, 
            text="Masuk  ➔", 
            command=self.handle_login,
            style="primary"
        )
        self.submit_btn.pack(fill="x", pady=(8, 16))
        
        # Enter key binding to submit
        self.root.bind("<Return>", lambda event: self.handle_login())

    def toggle_password_visibility(self):
        """Toggle password characters visibility between hidden and plaintext."""
        self.show_password = not self.show_password
        if self.show_password:
            self.password_entry.config(show="")
            self.toggle_btn.config(text="🙈")
        else:
            self.password_entry.config(show="*")
            self.toggle_btn.config(text="👁")

    def handle_login(self):
        """Get input fields, run validation check, and switch or display error."""
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        
        # Handle default placeholder check
        if username == "admin" and self.username_entry.cget("fg") == COLOR_OUTLINE:
            username = ""
            
        if not username or not password:
            messagebox.showerror("Login Gagal", "Username dan Password harus diisi.")
            return
            
        # Verify from controller
        if verify_login(username, password):
            # Close window and call success callback
            self.root.destroy()
            self.on_login_success()
        else:
            messagebox.showerror("Login Gagal", "Username atau password salah.")

    def run(self):
        """Run the main loop of the window."""
        self.root.mainloop()
