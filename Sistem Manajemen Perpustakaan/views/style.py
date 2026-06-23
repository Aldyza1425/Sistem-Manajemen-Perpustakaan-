import tkinter as tk
from tkinter import ttk

# --- Color Palette (Arsip Pustaka Modern / Pustaka Jaya Design) ---
COLOR_PRIMARY = "#00236f"            # Deep Blue
COLOR_PRIMARY_CONTAINER = "#1e3a8a"  # Darker Primary
COLOR_SECONDARY = "#515f74"          # Slate Gray
COLOR_TERTIARY = "#002e44"           # Dark Teal
COLOR_BACKGROUND = "#f7f9fb"         # Very Light Gray-Blue
COLOR_SURFACE = "#ffffff"            # White Card Surface
COLOR_OUTLINE = "#757682"            # Dark Gray Outline
COLOR_OUTLINE_VARIANT = "#c5c5d3"    # Light Gray Outline
COLOR_ON_PRIMARY = "#ffffff"
COLOR_ON_SURFACE = "#191c1e"
COLOR_ON_SURFACE_VARIANT = "#444651"
COLOR_ERROR_CONTAINER = "#ffdad6"
COLOR_ON_ERROR_CONTAINER = "#93000a"
COLOR_SUCCESS_BG = "#dcfce7"         # Light Green
COLOR_SUCCESS_FG = "#15803d"         # Dark Green
COLOR_WARNING_BG = "#fee2e2"         # Light Red/Yellow
COLOR_WARNING_FG = "#b91c1c"         # Dark Red

# --- Fonts ---
FONT_FAMILY = "Segoe UI" # fallback to Segoe UI which is standard and highly legible on Windows. Will specify sizes.

FONT_DISPLAY_LG = (FONT_FAMILY, 20, "bold")
FONT_HEADLINE_MD = (FONT_FAMILY, 14, "bold")
FONT_TITLE_SM = (FONT_FAMILY, 11, "bold")
FONT_BODY_MD = (FONT_FAMILY, 10, "normal")
FONT_BODY_SM = (FONT_FAMILY, 9, "normal")
FONT_LABEL_XS = (FONT_FAMILY, 8, "bold")

def apply_global_ttk_styles():
    """Configure global TTK styles for Treeview, Combobox, etc."""
    style = ttk.Style()
    # Use 'clam' theme as it allows color modifications on Windows
    if 'clam' in style.theme_names():
        style.theme_use('clam')
        
    # Style Treeview
    style.configure(
        "Treeview",
        background=COLOR_SURFACE,
        foreground=COLOR_ON_SURFACE,
        rowheight=32,
        fieldbackground=COLOR_SURFACE,
        font=FONT_BODY_MD,
        borderwidth=0
    )
    style.map(
        "Treeview",
        background=[('selected', '#e0e7ff')], # Soft primary container selection highlight
        foreground=[('selected', COLOR_PRIMARY)]
    )
    
    # Treeview Headings
    style.configure(
        "Treeview.Heading",
        background="#f1f5f9",
        foreground=COLOR_ON_SURFACE_VARIANT,
        font=FONT_TITLE_SM,
        borderwidth=0,
        relief="flat"
    )
    style.map(
        "Treeview.Heading",
        background=[('active', '#e2e8f0')]
    )
    
    # Style Combobox
    style.configure(
        "TCombobox",
        arrowcolor=COLOR_PRIMARY,
        background=COLOR_SURFACE,
        foreground=COLOR_ON_SURFACE,
        fieldbackground=COLOR_SURFACE,
        font=FONT_BODY_MD,
        borderwidth=1,
        relief="flat"
    )
    style.map(
        "TCombobox",
        fieldbackground=[('readonly', COLOR_SURFACE)],
        foreground=[('readonly', COLOR_ON_SURFACE)]
    )

def draw_rounded_rect(canvas, x1, y1, x2, y2, radius=8, **kwargs):
    """Draw a smoothed polygon simulating a rounded rectangle."""
    points = [
        x1+radius, y1,
        x2-radius, y1,
        x2, y1,
        x2, y1+radius,
        x2, y2-radius,
        x2, y2,
        x2-radius, y2,
        x1+radius, y2,
        x1, y2,
        x1, y2-radius,
        x1, y1+radius,
        x1, y1
    ]
    return canvas.create_polygon(points, **kwargs, smooth=True)

def create_rounded_frame(parent, radius=8, bg_color=COLOR_SURFACE, border_color=COLOR_OUTLINE_VARIANT, border_width=1, parent_bg=COLOR_BACKGROUND):
    """Create a canvas-based frame with slightly rounded corners."""
    canvas = tk.Canvas(parent, bg=parent_bg, bd=0, highlightthickness=0)
    
    def redraw(event):
        canvas.delete("all")
        w, h = event.width, event.height
        if w <= 1 or h <= 1:
            return
        draw_rounded_rect(
            canvas, 
            border_width, border_width, 
            w-border_width, h-border_width, 
            radius, 
            fill=bg_color, 
            outline=border_color, 
            width=border_width
        )
        
    canvas.bind("<Configure>", redraw)
    return canvas

def create_card_frame(parent, parent_bg=COLOR_BACKGROUND):
    """Create a modern card frame with slightly rounded corners."""
    return create_rounded_frame(parent, radius=12, bg_color=COLOR_SURFACE, border_color=COLOR_OUTLINE_VARIANT, border_width=1, parent_bg=parent_bg)

def create_styled_entry(parent, show=None, placeholder=""):
    """Create a styled text input with slightly rounded corners, hover, and focus effects."""
    parent_bg = COLOR_SURFACE
    try:
        parent_bg = parent.cget("bg")
    except Exception:
        pass
        
    canvas = tk.Canvas(parent, bg=parent_bg, bd=0, highlightthickness=0, height=36)
    
    entry = tk.Entry(
        canvas,
        bg=COLOR_SURFACE,
        fg=COLOR_ON_SURFACE,
        insertbackground=COLOR_ON_SURFACE,
        font=FONT_BODY_MD,
        show=show,
        relief="flat",
        bd=0
    )
    
    is_focused = False
    is_hovered = False
    
    def draw_border(event=None):
        canvas.delete("border")
        w = canvas.winfo_width()
        h = canvas.winfo_height()
        if w <= 1 or h <= 1:
            w, h = 200, 36
            
        color = COLOR_OUTLINE_VARIANT
        if is_focused:
            color = COLOR_PRIMARY
        elif is_hovered:
            color = COLOR_SECONDARY
            
        draw_rounded_rect(canvas, 1, 1, w-1, h-1, radius=6, fill=COLOR_SURFACE, outline=color, width=1, tags="border")
        canvas.tag_raise("window")
        
    entry_id = canvas.create_window(0, 0, window=entry, anchor="w", tags="window")
    
    def on_resize(event):
        w = event.width
        h = event.height
        canvas.itemconfig(entry_id, width=w-16, height=h-12)
        canvas.coords(entry_id, 8, h/2)
        draw_border()
        
    def on_focus_in(e):
        nonlocal is_focused
        is_focused = True
        draw_border()
        if placeholder and entry.get() == placeholder:
            entry.delete(0, tk.END)
            entry.config(fg=COLOR_ON_SURFACE)
            
    def on_focus_out(e):
        nonlocal is_focused
        is_focused = False
        draw_border()
        if placeholder and not entry.get():
            entry.insert(0, placeholder)
            entry.config(fg=COLOR_OUTLINE)
            
    def on_hover_enter(e):
        nonlocal is_hovered
        is_hovered = True
        draw_border()
        
    def on_hover_leave(e):
        nonlocal is_hovered
        is_hovered = False
        draw_border()
        
    canvas.bind("<Configure>", on_resize)
    entry.bind("<FocusIn>", on_focus_in)
    entry.bind("<FocusOut>", on_focus_out)
    entry.bind("<Enter>", on_hover_enter)
    entry.bind("<Leave>", on_hover_leave)
    canvas.bind("<Enter>", on_hover_enter)
    canvas.bind("<Leave>", on_hover_leave)
    
    if placeholder:
        entry.insert(0, placeholder)
        entry.config(fg=COLOR_OUTLINE)
        
    return canvas, entry

def create_styled_button(parent, text, command, style="primary", width=None):
    """Create a button with slightly rounded corners and smooth hover transitions."""
    if style == "primary":
        bg_color = COLOR_PRIMARY
        fg_color = COLOR_ON_PRIMARY
        hover_color = "#1d3557"
    elif style == "secondary":
        bg_color = COLOR_SURFACE
        fg_color = COLOR_PRIMARY
        hover_color = "#f1f5f9"
    elif style == "danger":
        bg_color = COLOR_WARNING_FG
        fg_color = COLOR_ON_PRIMARY
        hover_color = "#991b1b"
    elif style == "sidebar_active":
        bg_color = "#1e293b" # active dark state
        fg_color = COLOR_ON_PRIMARY
        hover_color = "#1e293b"
    else: # sidebar_inactive
        bg_color = "transparent"
        fg_color = "#94a3b8"
        hover_color = "#1e293b"
        
    if style in ["sidebar_active", "sidebar_inactive", "logout"]:
        btn = tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg_color if bg_color != "transparent" else COLOR_PRIMARY,
            fg=fg_color,
            font=FONT_TITLE_SM,
            relief="flat",
            bd=0,
            cursor="hand2",
            padx=12,
            pady=8,
            activebackground=hover_color if hover_color != "transparent" else bg_color,
            activeforeground=fg_color
        )
        if width:
            btn.config(width=width)
        return btn
        
    parent_bg = COLOR_SURFACE
    try:
        parent_bg = parent.cget("bg")
    except Exception:
        pass
        
    canvas = tk.Canvas(parent, bg=parent_bg, bd=0, highlightthickness=0, height=36, cursor="hand2")
    is_hovered = False
    
    def draw_btn():
        canvas.delete("all")
        w = canvas.winfo_width()
        h = canvas.winfo_height()
        if w <= 1 or h <= 1:
            w, h = 100, 36
            
        color = hover_color if is_hovered else bg_color
        
        if style == "secondary":
            draw_rounded_rect(canvas, 1, 1, w-1, h-1, radius=6, fill=color, outline=COLOR_PRIMARY, width=1)
        else:
            draw_rounded_rect(canvas, 0, 0, w, h, radius=6, fill=color, outline="", width=0)
            
        canvas.create_text(w/2, h/2, text=text, fill=fg_color, font=FONT_TITLE_SM, justify="center")
        
    def on_resize(event):
        draw_btn()
        
    def on_enter(e):
        nonlocal is_hovered
        is_hovered = True
        draw_btn()
        
    def on_leave(e):
        nonlocal is_hovered
        is_hovered = False
        draw_btn()
        
    def on_click(e):
        if command:
            command()
            
    canvas.bind("<Configure>", on_resize)
    canvas.bind("<Enter>", on_enter)
    canvas.bind("<Leave>", on_leave)
    canvas.bind("<Button-1>", on_click)
    
    return canvas
