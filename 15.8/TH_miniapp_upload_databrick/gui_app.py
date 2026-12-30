"""
Databricks Audio Auto-Uploader Desktop GUI (Tkinter Native App)
Giao diện ứng dụng máy tính dành cho người dùng thích thao tác trực tiếp dạng cửa sổ phần mềm.
"""

import os
import sys
import threading
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime

import database
from core_uploader import uploader_core

class DatabricksUploaderDesktopApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Databricks Audio Auto-Uploader MiniApp")
        self.root.geometry("880x680")
        self.root.minsize(780, 580)
        
        # Thiết lập style
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        self.create_widgets()
        self.load_config_to_ui()
        self.refresh_file_list()

    def create_widgets(self):
        # Header Frame
        header_frame = tk.Frame(self.root, bg="#1e293b", height=70)
        header_frame.pack(fill="x", side="top")
        
        title_label = tk.Label(
            header_frame, 
            text="☁️ Databricks Audio Auto-Uploader MiniApp", 
            font=("Segoe UI", 15, "bold"), 
            fg="#f8fafc", 
            bg="#1e293b"
        )
        title_label.pack(side="left", padx=20, pady=15)

        self.conn_status_label = tk.Label(
            header_frame,
            text="⚪ Chưa kiểm tra kết nối",
            font=("Segoe UI", 9, "bold"),
            fg="#94a3b8",
            bg="#1e293b"
        )
        self.conn_status_label.pack(side="right", padx=20, pady=15)

        # Main Notebook (Tabs)
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=12, pady=10)

        # Tab 1: Upload & File Management
        self.tab_files = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_files, text=" 📂 Quản Lý & Tải Lên ")

        # Tab 2: Settings
        self.tab_settings = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_settings, text=" ⚙️ Cấu Hình Databricks ")

        # Tab 3: Logs
        self.tab_logs = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_logs, text=" 📜 Nhật Ký Hệ Thống ")

        self.setup_tab_files()
        self.setup_tab_settings()
        self.setup_tab_logs()

    def setup_tab_files(self):
        # Toolbar
        toolbar = ttk.Frame(self.tab_files, padding=10)
        toolbar.pack(fill="x")

        ttk.Label(toolbar, text="📁 Thư mục âm thanh:").pack(side="left", padx=5)
        self.lbl_folder = ttk.Label(toolbar, text="...", font=("Segoe UI", 9, "italic"), foreground="#2563eb")
        self.lbl_folder.pack(side="left", padx=5)

        btn_browse = ttk.Button(toolbar, text="Chọn Thư Mục...", command=self.browse_folder)
        btn_browse.pack(side="left", padx=10)

        btn_refresh = ttk.Button(toolbar, text="🔄 Quét Lại", command=self.refresh_file_list)
        btn_refresh.pack(side="left", padx=5)

        self.btn_upload_all = ttk.Button(toolbar, text="⚡ Upload Tất Cả", command=self.start_upload_all)
        self.btn_upload_all.pack(side="right", padx=5)

        # Progress bar
        self.progress_frame = ttk.Frame(self.tab_files, padding=(10, 0))
        self.progress_frame.pack(fill="x")
        self.progress_bar = ttk.Progressbar(self.progress_frame, mode="determinate")
        self.progress_bar.pack(fill="x", pady=5)
        self.lbl_progress = ttk.Label(self.progress_frame, text="Sẵn sàng.", font=("Segoe UI", 8))
        self.lbl_progress.pack(anchor="w")

        # Treeview (File List)
        tree_frame = ttk.Frame(self.tab_files, padding=10)
        tree_frame.pack(fill="both", expand=True)

        columns = ("name", "size", "mtime", "status", "volume_dest")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings", selectmode="browse")
        
        self.tree.heading("name", text="Tên File Âm Thanh")
        self.tree.heading("size", text="Dung Lượng (MB)")
        self.tree.heading("mtime", text="Ngày Sửa Đổi")
        self.tree.heading("status", text="Trạng Thái")
        self.tree.heading("volume_dest", text="Đường Dẫn Volume")

        self.tree.column("name", width=220)
        self.tree.column("size", width=110, anchor="center")
        self.tree.column("mtime", width=150, anchor="center")
        self.tree.column("status", width=120, anchor="center")
        self.tree.column("volume_dest", width=240)

        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Double click to upload single file
        self.tree.bind("<Double-1>", self.on_file_double_click)

    def setup_tab_settings(self):
        form_frame = ttk.Frame(self.tab_settings, padding=20)
        form_frame.pack(fill="both", expand=True)

        # Databricks Host
        ttk.Label(form_frame, text="Databricks Host URL:", font=("Segoe UI", 9, "bold")).grid(row=0, column=0, sticky="w", pady=8)
        self.ent_host = ttk.Entry(form_frame, width=65)
        self.ent_host.grid(row=0, column=1, sticky="ew", pady=8, padx=10)

        # Databricks Token
        ttk.Label(form_frame, text="Personal Access Token (PAT):", font=("Segoe UI", 9, "bold")).grid(row=1, column=0, sticky="w", pady=8)
        self.ent_token = ttk.Entry(form_frame, width=65, show="*")
        self.ent_token.grid(row=1, column=1, sticky="ew", pady=8, padx=10)

        # Local Folder
        ttk.Label(form_frame, text="Local Audio Folder:", font=("Segoe UI", 9, "bold")).grid(row=2, column=0, sticky="w", pady=8)
        self.ent_folder = ttk.Entry(form_frame, width=65)
        self.ent_folder.grid(row=2, column=1, sticky="ew", pady=8, padx=10)

        # Volume Path
        ttk.Label(form_frame, text="Databricks Volume Path:", font=("Segoe UI", 9, "bold")).grid(row=3, column=0, sticky="w", pady=8)
        self.ent_volume = ttk.Entry(form_frame, width=65)
        self.ent_volume.grid(row=3, column=1, sticky="ew", pady=8, padx=10)

        # File Extensions
        ttk.Label(form_frame, text="Định Dạng File (.mp3, .wav...):", font=("Segoe UI", 9, "bold")).grid(row=4, column=0, sticky="w", pady=8)
        self.ent_exts = ttk.Entry(form_frame, width=65)
        self.ent_exts.grid(row=4, column=1, sticky="ew", pady=8, padx=10)

        # Actions
        btn_box = ttk.Frame(form_frame, padding=(0, 20))
        btn_box.grid(row=5, column=0, columnspan=2, sticky="e")

        btn_test = ttk.Button(btn_box, text="🔌 Thử Nghiệm Kết Nối", command=self.test_connection)
        btn_test.pack(side="left", padx=5)

        btn_save = ttk.Button(btn_box, text="💾 Lưu Cấu Hình", command=self.save_config)
        btn_save.pack(side="left", padx=5)

        form_frame.columnconfigure(1, weight=1)

    def setup_tab_logs(self):
        log_frame = ttk.Frame(self.tab_logs, padding=10)
        log_frame.pack(fill="both", expand=True)

        toolbar_logs = ttk.Frame(log_frame)
        toolbar_logs.pack(fill="x", pady=5)

        ttk.Button(toolbar_logs, text="🔄 Làm Mới Logs", command=self.load_logs).pack(side="left", padx=5)
        ttk.Button(toolbar_logs, text="🗑️ Xóa Logs", command=self.clear_logs).pack(side="left", padx=5)

        self.txt_logs = tk.Text(log_frame, bg="#0f172a", fg="#e2e8f0", font=("Consolas", 9), wrap="word")
        self.txt_logs.pack(fill="both", expand=True, side="left")

        scrollbar = ttk.Scrollbar(log_frame, orient="vertical", command=self.txt_logs.yview)
        self.txt_logs.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")

    def load_config_to_ui(self):
        cfg = uploader_core.load_config()
        self.ent_host.delete(0, tk.END)
        self.ent_host.insert(0, cfg.get("databricks_host", ""))

        self.ent_token.delete(0, tk.END)
        self.ent_token.insert(0, cfg.get("databricks_token", ""))

        self.ent_folder.delete(0, tk.END)
        self.ent_folder.insert(0, cfg.get("local_folder", ""))

        self.ent_volume.delete(0, tk.END)
        self.ent_volume.insert(0, cfg.get("volume_path", ""))

        self.ent_exts.delete(0, tk.END)
        self.ent_exts.insert(0, ", ".join(cfg.get("file_extensions", [])))

        self.lbl_folder.config(text=cfg.get("local_folder", "..."))

    def save_config(self):
        ext_list = [e.strip() for e in self.ent_exts.get().split(",") if e.strip()]
        new_cfg = {
            "databricks_host": self.ent_host.get().strip(),
            "databricks_token": self.ent_token.get().strip(),
            "local_folder": self.ent_folder.get().strip(),
            "volume_path": self.ent_volume.get().strip(),
            "file_extensions": ext_list
        }
        uploader_core.save_config(new_cfg)
        self.lbl_folder.config(text=new_cfg["local_folder"])
        messagebox.showinfo("Thông báo", "Đã lưu cấu hình thành công!")
        self.refresh_file_list()

    def test_connection(self):
        host = self.ent_host.get().strip()
        token = self.ent_token.get().strip()
        
        self.conn_status_label.config(text="🟡 Đang kiểm tra...", fg="#f59e0b")
        self.root.update()

        def _test():
            ok, msg = uploader_core.test_connection(host, token)
            if ok:
                self.conn_status_label.config(text="🟢 Đã kết nối Databricks", fg="#10b981")
                messagebox.showinfo("Thành công", msg)
            else:
                self.conn_status_label.config(text="🔴 Mất kết nối / Sai Token", fg="#ef4444")
                messagebox.showerror("Thất bại", msg)

        threading.Thread(target=_test, daemon=True).start()

    def browse_folder(self):
        folder = filedialog.askdirectory(initialdir=self.ent_folder.get() or "D:\\")
        if folder:
            self.ent_folder.delete(0, tk.END)
            self.ent_folder.insert(0, folder)
            self.lbl_folder.config(text=folder)
            uploader_core.save_config({"local_folder": folder})
            self.refresh_file_list()

    def refresh_file_list(self):
        for row in self.tree.get_children():
            self.tree.delete(row)

        files = uploader_core.scan_local_files()
        for f in files:
            status_text = "Đã đồng bộ" if f["status"] == "UPLOADED" else ("Đã sửa đổi" if f["status"] == "MODIFIED" else "Chờ upload")
            self.tree.insert("", "end", values=(
                f["file_name"],
                f"{f['file_size_mb']} MB",
                f["file_mtime_str"],
                status_text,
                f["volume_path"]
            ), tags=(f["local_path"],))

    def on_file_double_click(self, event):
        selected_item = self.tree.selection()
        if not selected_item:
            return
        item_values = self.tree.item(selected_item[0], "values")
        file_name = item_values[0]
        
        # Get full path
        cfg = uploader_core.load_config()
        full_path = os.path.join(cfg.get("local_folder", ""), file_name)

        if messagebox.askyesno("Xác nhận", f"Bạn có muốn upload file '{file_name}' lên Databricks ngay bây giờ?"):
            self.upload_single_file_bg(full_path)

    def upload_single_file_bg(self, path):
        def _worker():
            self.lbl_progress.config(text=f"Đang upload: {os.path.basename(path)}...")
            ok, msg = uploader_core.upload_single_file(path)
            self.lbl_progress.config(text="Hoàn tất." if ok else f"Lỗi: {msg}")
            self.refresh_file_list()
            self.load_logs()

        threading.Thread(target=_worker, daemon=True).start()

    def start_upload_all(self):
        self.btn_upload_all.config(state="disabled")
        uploader_core.sync_all_pending_files()
        
        def _monitor():
            while uploader_core.is_uploading:
                pct = uploader_core.upload_progress_pct
                self.progress_bar["value"] = pct
                self.lbl_progress.config(text=f"Đang tải lên: {uploader_core.current_upload_file} ({pct}%)")
                self.root.update()
                threading.Event().wait(0.5)

            self.progress_bar["value"] = 100
            self.lbl_progress.config(text="Hoàn tất toàn bộ file cần tải lên.")
            self.btn_upload_all.config(state="normal")
            self.refresh_file_list()
            self.load_logs()

        threading.Thread(target=_monitor, daemon=True).start()

    def load_logs(self):
        logs = database.get_recent_logs(80)
        self.txt_logs.delete("1.0", tk.END)
        for l in logs:
            self.txt_logs.insert(tk.END, f"[{l['timestamp']}] [{l['level']}] {l['message']}\n")

    def clear_logs(self):
        database.clear_logs()
        self.txt_logs.delete("1.0", tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = DatabricksUploaderDesktopApp(root)
    root.mainloop()
