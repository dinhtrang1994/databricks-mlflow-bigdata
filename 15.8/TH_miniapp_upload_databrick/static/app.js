/**
 * Databricks Audio Auto-Uploader Web MiniApp Frontend Logic
 */

document.addEventListener("DOMContentLoaded", () => {
    // --- State Variables ---
    let appState = {
        config: {},
        files: [],
        isUploading: false,
        activeTab: "tab-files"
    };

    // --- DOM Elements ---
    const connectionBadge = document.getElementById("connection-badge");
    const connText = document.getElementById("conn-text");
    const btnQuickTest = document.getElementById("btn-quick-test");

    // KPI Elements
    const kpiTotalFiles = document.getElementById("kpi-total-files");
    const kpiTotalSize = document.getElementById("kpi-total-size");
    const kpiUploadedFiles = document.getElementById("kpi-uploaded-files");
    const kpiPendingFiles = document.getElementById("kpi-pending-files");
    const autoSyncToggle = document.getElementById("auto-sync-toggle");
    const autoSyncStatusText = document.getElementById("auto-sync-status-text");
    const kpiLastSync = document.getElementById("kpi-last-sync");

    // Upload Progress Banner
    const uploadBanner = document.getElementById("upload-banner");
    const uploadingFileName = document.getElementById("uploading-file-name");
    const uploadProgressNumber = document.getElementById("upload-progress-number");
    const uploadProgressBar = document.getElementById("upload-progress-bar");

    // Files Tab
    const currentFolderDisplay = document.getElementById("current-folder-display");
    const btnRefreshFiles = document.getElementById("btn-refresh-files");
    const btnUploadAll = document.getElementById("btn-upload-all");
    const filesTableBody = document.getElementById("files-table-body");

    // Config Tab
    const configForm = document.getElementById("config-form");
    const cfgHost = document.getElementById("cfg-host");
    const cfgToken = document.getElementById("cfg-token");
    const btnToggleToken = document.getElementById("btn-toggle-token");
    const cfgLocalFolder = document.getElementById("cfg-local-folder");
    const cfgVolumePath = document.getElementById("cfg-volume-path");
    const cfgExtensions = document.getElementById("cfg-extensions");
    const cfgInterval = document.getElementById("cfg-interval");
    const btnTestConfig = document.getElementById("btn-test-config");

    // Logs & History Tab
    const historyContainer = document.getElementById("history-container");
    const terminalLogs = document.getElementById("terminal-logs");
    const btnClearHistory = document.getElementById("btn-clear-history");
    const btnCopyLogs = document.getElementById("btn-copy-logs");
    const btnClearLogs = document.getElementById("btn-clear-logs");

    // Toast Container
    const toastContainer = document.getElementById("toast-container");

    // =========================================================================
    // 🔔 TOAST NOTIFICATIONS
    // =========================================================================
    function showToast(message, type = "info") {
        const toast = document.createElement("div");
        toast.className = `toast toast-${type}`;
        
        let icon = "fa-info-circle";
        if (type === "success") icon = "fa-circle-check";
        if (type === "error") icon = "fa-circle-xmark";
        if (type === "warning") icon = "fa-triangle-exclamation";

        toast.innerHTML = `<i class="fa-solid ${icon}"></i><span>${message}</span>`;
        toastContainer.appendChild(toast);

        setTimeout(() => {
            toast.style.opacity = "0";
            toast.style.transform = "translateX(50px)";
            toast.style.transition = "all 0.3s ease";
            setTimeout(() => toast.remove(), 300);
        }, 4000);
    }

    // =========================================================================
    // 📑 TAB SWITCHING
    // =========================================================================
    document.querySelectorAll(".tab-btn").forEach(btn => {
        btn.addEventListener("click", () => {
            document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
            document.querySelectorAll(".tab-content").forEach(c => c.classList.remove("active"));
            
            btn.classList.add("active");
            const target = btn.getAttribute("data-tab");
            document.getElementById(target).classList.add("active");
            appState.activeTab = target;

            if (target === "tab-logs") {
                loadHistory();
                loadLogs();
            } else if (target === "tab-files") {
                loadFiles();
            }
        });
    });

    // =========================================================================
    // 🌐 API CALLS & DATA SYNC
    // =========================================================================

    // 1. Load Configuration
    async function loadConfig() {
        try {
            const res = await fetch("/api/config");
            const data = await res.json();
            if (data.status === "success") {
                appState.config = data.data;
                cfgHost.value = appState.config.databricks_host || "";
                cfgToken.value = appState.config.databricks_token || "";
                cfgLocalFolder.value = appState.config.local_folder || "";
                cfgVolumePath.value = appState.config.volume_path || "";
                cfgExtensions.value = (appState.config.file_extensions || []).join(", ");
                cfgInterval.value = appState.config.auto_sync_interval_minutes || 60;
                
                autoSyncToggle.checked = !!appState.config.auto_sync_enabled;
                updateAutoSyncLabel(autoSyncToggle.checked);
                
                currentFolderDisplay.textContent = appState.config.local_folder || "Chưa cấu hình";
                if (appState.config.last_sync_time) {
                    kpiLastSync.textContent = `Lần cuối: ${appState.config.last_sync_time}`;
                }

                // Check connection after loading config
                checkConnectionQuick();
            }
        } catch (err) {
            console.error("Lỗi nạp cấu hình:", err);
        }
    }

    // 2. Test Connection
    async function testDatabricksConnection(host, token) {
        setConnectionState("checking", "Đang kiểm tra kết nối...");
        try {
            const res = await fetch("/api/test-connection", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ databricks_host: host, databricks_token: token })
            });
            const data = await res.json();
            if (data.success) {
                setConnectionState("connected", "Đã kết nối Databricks");
                showToast(data.message, "success");
            } else {
                setConnectionState("disconnected", "Mất kết nối / Sai Token");
                showToast(data.message, "error");
            }
        } catch (err) {
            setConnectionState("disconnected", "Lỗi mạng / Không phản hồi");
            showToast("Không thể kết nối tới server backend: " + err.message, "error");
        }
    }

    function checkConnectionQuick() {
        testDatabricksConnection(appState.config.databricks_host, appState.config.databricks_token);
    }

    function setConnectionState(state, text) {
        connectionBadge.className = `badge badge-${state}`;
        connText.textContent = text;
    }

    // 3. Load & Render Files
    async function loadFiles() {
        try {
            const res = await fetch("/api/files");
            const data = await res.json();
            if (data.status === "success") {
                appState.files = data.files;
                
                // Update KPIs
                kpiTotalFiles.textContent = data.summary.total_files;
                kpiTotalSize.textContent = `${data.summary.total_size_mb} MB`;
                kpiUploadedFiles.textContent = data.summary.uploaded_files;
                kpiPendingFiles.textContent = data.summary.pending_files;

                renderFilesTable(data.files);
            }
        } catch (err) {
            console.error("Lỗi đọc danh sách file:", err);
            filesTableBody.innerHTML = `<tr><td colspan="7" class="text-center py-4 text-warning">Không thể quét file: ${err.message}</td></tr>`;
        }
    }

    function renderFilesTable(files) {
        if (!files || files.length === 0) {
            filesTableBody.innerHTML = `
                <tr>
                    <td colspan="7" class="text-center py-4 text-dim">
                        <i class="fa-solid fa-folder-open" style="font-size: 28px; margin-bottom: 8px; display: block; opacity: 0.5;"></i>
                        Không tìm thấy file âm thanh nào trong thư mục được cấu hình.
                    </td>
                </tr>
            `;
            return;
        }

        filesTableBody.innerHTML = files.map(f => {
            let statusBadge = "";
            let actionBtn = "";

            if (f.status === "UPLOADED") {
                statusBadge = `<span class="status-chip status-uploaded"><i class="fa-solid fa-check"></i> Đã đồng bộ</span>`;
                actionBtn = `<button class="btn btn-sm btn-secondary" onclick="uploadSingleFile('${encodeURIComponent(f.local_path)}')"><i class="fa-solid fa-rotate"></i> Upload lại</button>`;
            } else if (f.status === "MODIFIED") {
                statusBadge = `<span class="status-chip status-modified"><i class="fa-solid fa-pen"></i> Đã sửa đổi</span>`;
                actionBtn = `<button class="btn btn-sm btn-primary" onclick="uploadSingleFile('${encodeURIComponent(f.local_path)}')"><i class="fa-solid fa-arrow-up"></i> Cập nhật</button>`;
            } else if (f.status === "FAILED") {
                statusBadge = `<span class="status-chip status-failed"><i class="fa-solid fa-triangle-exclamation"></i> Lỗi tải</span>`;
                actionBtn = `<button class="btn btn-sm btn-primary" onclick="uploadSingleFile('${encodeURIComponent(f.local_path)}')"><i class="fa-solid fa-rotate-right"></i> Thử lại</button>`;
            } else {
                statusBadge = `<span class="status-chip status-pending"><i class="fa-solid fa-clock"></i> Chờ tải</span>`;
                actionBtn = `<button class="btn btn-sm btn-primary" onclick="uploadSingleFile('${encodeURIComponent(f.local_path)}')"><i class="fa-solid fa-arrow-up"></i> Upload</button>`;
            }

            return `
                <tr>
                    <td><span class="file-ext-tag">${f.extension.toUpperCase().replace('.', '')}</span></td>
                    <td><strong>${f.file_name}</strong></td>
                    <td>${f.file_size_mb} MB</td>
                    <td><small class="text-dim">${f.file_mtime_str}</small></td>
                    <td>${statusBadge}</td>
                    <td><code class="text-dim" style="font-size: 0.78rem;">${f.volume_path}</code></td>
                    <td>${actionBtn}</td>
                </tr>
            `;
        }).join("");
    }

    // 4. Single File Upload
    window.uploadSingleFile = async function(encodedPath) {
        const localPath = decodeURIComponent(encodedPath);
        showToast("Đang bắt đầu tải lên file...", "info");
        try {
            const res = await fetch("/api/upload-file", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ local_path: localPath })
            });
            const data = await res.json();
            if (data.success) {
                showToast(data.message, "success");
            } else {
                showToast(data.message, "error");
            }
            loadFiles();
            loadLogs();
        } catch (err) {
            showToast("Lỗi upload: " + err.message, "error");
        }
    };

    // 5. Upload All Pending Files
    btnUploadAll.addEventListener("click", async () => {
        btnUploadAll.disabled = true;
        btnUploadAll.innerHTML = `<i class="fa-solid fa-spinner fa-spin"></i> Đang tải...`;
        try {
            const res = await fetch("/api/upload-all", { method: "POST" });
            const data = await res.json();
            showToast(data.message, "info");
        } catch (err) {
            showToast("Lỗi kích hoạt upload: " + err.message, "error");
        }
    });

    // 6. Polling Realtime Status
    async function pollStatus() {
        try {
            const res = await fetch("/api/status");
            const data = await res.json();
            
            appState.isUploading = data.is_uploading;

            if (data.is_uploading) {
                uploadBanner.classList.remove("hidden");
                uploadingFileName.textContent = data.current_file || "Đang xử lý...";
                uploadProgressNumber.textContent = `${data.progress_pct}%`;
                uploadProgressBar.style.width = `${data.progress_pct}%`;
                btnUploadAll.disabled = true;
            } else {
                uploadBanner.classList.add("hidden");
                btnUploadAll.disabled = false;
                btnUploadAll.innerHTML = `<i class="fa-solid fa-bolt"></i> Upload Tất Cả File Chờ`;
            }

            if (data.last_sync_time) {
                kpiLastSync.textContent = `Lần cuối: ${data.last_sync_time}`;
            }

            // If on logs tab, continuously update logs
            if (appState.activeTab === "tab-logs") {
                loadLogs();
            }
        } catch (err) {
            // Silence network polling errors
        }
    }

    // 7. Load Logs
    async function loadLogs() {
        try {
            const res = await fetch("/api/logs?limit=80");
            const data = await res.json();
            if (data.status === "success") {
                renderLogs(data.logs);
            }
        } catch (err) {
            console.error("Lỗi đọc logs:", err);
        }
    }

    function renderLogs(logs) {
        if (!logs || logs.length === 0) {
            terminalLogs.innerHTML = `<div class="text-dim">Chưa có bản ghi nhật ký nào.</div>`;
            return;
        }

        terminalLogs.innerHTML = logs.map(l => {
            let colorClass = "log-info";
            if (l.level === "SUCCESS") colorClass = "log-success";
            if (l.level === "WARNING") colorClass = "log-warning";
            if (l.level === "ERROR") colorClass = "log-error";

            return `<div class="log-line"><span class="text-dim">[${l.timestamp}]</span> <span class="${colorClass}">[${l.level}]</span> ${escapeHtml(l.message)}</div>`;
        }).join("");
    }

    // 8. Load History
    async function loadHistory() {
        try {
            const res = await fetch("/api/history");
            const data = await res.json();
            if (data.status === "success") {
                renderHistory(data.history);
            }
        } catch (err) {
            console.error("Lỗi đọc history:", err);
        }
    }

    function renderHistory(history) {
        if (!history || history.length === 0) {
            historyContainer.innerHTML = `<div class="text-dim text-center py-4">Chưa có lịch sử upload nào.</div>`;
            return;
        }

        historyContainer.innerHTML = history.map(h => {
            const isSuccess = h.status === "SUCCESS";
            const icon = isSuccess ? "fa-circle-check text-success" : "fa-circle-xmark text-danger";
            return `
                <div class="history-item">
                    <div>
                        <div class="history-title"><i class="fa-solid ${icon}"></i> ${h.file_name}</div>
                        <div class="history-meta">
                            <span>Dung lượng: ${(h.file_size/1024/1024).toFixed(2)} MB</span> &bull; 
                            <span>Thời gian: ${h.uploaded_at}</span> &bull; 
                            <span>Tốc độ: ${h.duration_seconds}s</span>
                        </div>
                    </div>
                </div>
            `;
        }).join("");
    }

    // 9. Auto-Sync Toggle
    autoSyncToggle.addEventListener("change", async () => {
        try {
            const res = await fetch("/api/auto-sync/toggle", { method: "POST" });
            const data = await res.json();
            updateAutoSyncLabel(data.auto_sync_enabled);
            showToast(data.auto_sync_enabled ? "Đã bật chế độ Auto-Sync ngầm." : "Đã tắt Auto-Sync.", "info");
        } catch (err) {
            showToast("Lỗi chuyển đổi Auto-Sync: " + err.message, "error");
        }
    });

    function updateAutoSyncLabel(enabled) {
        autoSyncStatusText.textContent = enabled ? "Đang bật" : "Đang tắt";
        autoSyncStatusText.className = enabled ? "sync-status-label text-success" : "sync-status-label text-dim";
    }

    // 10. Save Configuration
    configForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        const payload = {
            databricks_host: cfgHost.value.trim(),
            databricks_token: cfgToken.value.trim(),
            local_folder: cfgLocalFolder.value.trim(),
            volume_path: cfgVolumePath.value.trim(),
            file_extensions: cfgExtensions.value.split(",").map(s => s.trim()).filter(s => s),
            auto_sync_enabled: autoSyncToggle.checked,
            auto_sync_interval_minutes: parseInt(cfgInterval.value, 10) || 60
        };

        try {
            const res = await fetch("/api/config", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(payload)
            });
            const data = await res.json();
            if (data.status === "success") {
                showToast(data.message, "success");
                loadConfig();
            }
        } catch (err) {
            showToast("Lỗi lưu cấu hình: " + err.message, "error");
        }
    });

    // 11. Helper Buttons
    btnTestConfig.addEventListener("click", () => {
        testDatabricksConnection(cfgHost.value.trim(), cfgToken.value.trim());
    });

    btnQuickTest.addEventListener("click", checkConnectionQuick);
    btnRefreshFiles.addEventListener("click", () => {
        loadFiles();
        showToast("Đã làm mới danh sách file.", "info");
    });

    btnToggleToken.addEventListener("click", () => {
        const type = cfgToken.getAttribute("type") === "password" ? "text" : "password";
        cfgToken.setAttribute("type", type);
        btnToggleToken.innerHTML = type === "password" ? '<i class="fa-solid fa-eye"></i>' : '<i class="fa-solid fa-eye-slash"></i>';
    });

    btnClearHistory.addEventListener("click", async () => {
        if (!confirm("Bạn có chắc chắn muốn xóa toàn bộ lịch sử upload?")) return;
        await fetch("/api/history/clear", { method: "POST" });
        loadHistory();
        loadFiles();
        showToast("Đã xóa lịch sử upload.", "info");
    });

    btnClearLogs.addEventListener("click", async () => {
        await fetch("/api/logs/clear", { method: "POST" });
        loadLogs();
        showToast("Đã xóa toàn bộ nhật ký.", "info");
    });

    btnCopyLogs.addEventListener("click", () => {
        const text = terminalLogs.innerText;
        navigator.clipboard.writeText(text).then(() => {
            showToast("Đã sao chép toàn bộ nhật ký vào Clipboard!", "success");
        });
    });

    function escapeHtml(str) {
        return str.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
    }

    // --- Init & Timers ---
    loadConfig();
    loadFiles();
    setInterval(pollStatus, 2000);
});
