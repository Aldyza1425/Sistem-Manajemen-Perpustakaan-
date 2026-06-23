from database.connection import init_db
from views.login import LoginWindow
from views.dashboard import DashboardWindow

def start_login_flow():
    """Start the login flow by instantiating the Login Window."""
    login_win = LoginWindow(on_login_success=start_dashboard_flow)
    login_win.run()

def start_dashboard_flow():
    """Start the main dashboard flow after successful login validation."""
    dashboard_win = DashboardWindow(on_logout_callback=start_login_flow)
    dashboard_win.run()

def main():
    # 1. Initialize SQLite Database Schema & Admin user
    init_db()
    
    # 2. Launch Login View
    start_login_flow()

if __name__ == "__main__":
    main()
