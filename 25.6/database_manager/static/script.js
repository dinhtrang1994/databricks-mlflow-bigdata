let currentTables = [];
let currentColumns = [];
let selectedTable = "";

function getConnectionParams() {
    return {
        host: document.getElementById("db-host").value.trim(),
        username: document.getElementById("db-username").value.trim(),
        password: document.getElementById("db-password").value,
        database: document.getElementById("db-database").value.trim()
    };
}

async function connectDatabase() {
    const params = getConnectionParams();
    const statusMsg = document.getElementById("conn-status-message");
    
    statusMsg.className = "status-badge status-idle";
    statusMsg.innerText = "Đang kết nối...";

    try {
        const response = await fetch("/api/db/connect", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(params)
        });

        if (!response.ok) {
            const err = await response.json();
            throw new Error(err.detail || "Không thể kết nối CSDL.");
        }

        const data = await response.json();
        
        statusMsg.className = "status-badge status-success";
        statusMsg.innerText = "Kết nối thành công!";
        
        currentTables = data.tables;
        renderTablesList(currentTables);

    } catch (error) {
        console.error("Connection error:", error);
        statusMsg.className = "status-badge status-error";
        statusMsg.innerText = error.message;
        
        // Reset lists
        renderTablesList([]);
    }
}

function renderTablesList(tables) {
    const listEl = document.getElementById("vps-tables-list");
    listEl.innerHTML = "";
    
    if (tables.length === 0) {
        listEl.innerHTML = `<li class="empty-list-item">Vui lòng kết nối database...</li>`;
        return;
    }

    tables.forEach(table => {
        const li = document.createElement("li");
        li.innerText = table;
        li.onclick = () => selectActiveTable(table, li);
        listEl.appendChild(li);
    });
}

function selectActiveTable(tableName, element) {
    // Set active style in list
    const items = document.querySelectorAll("#vps-tables-list li");
    items.forEach(item => item.classList.remove("active"));
    if (element) element.classList.add("active");

    selectedTable = tableName;
    document.getElementById("db-table-name").value = tableName;
    
    loadTableColumns();
}

async function loadTableColumns() {
    const tableName = document.getElementById("db-table-name").value.trim();
    if (!tableName) return;
    
    selectedTable = tableName;
    const params = { ...getConnectionParams(), table_name: tableName };

    try {
        // 1. Load columns structure
        const colRes = await fetch("/api/db/table-columns", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(params)
        });

        if (!colRes.ok) {
            const err = await colRes.json();
            throw new Error(err.detail || "Không thể tải cột.");
        }

        const colData = await colRes.ok ? await colRes.json() : { columns: [] };
        currentColumns = colData.columns || [];
        updateColumnsUI(currentColumns);

        // 2. Load preview rows
        loadTablePreview();

    } catch (error) {
        console.error("Load columns error:", error);
        alert(error.message);
    }
}

function updateColumnsUI(columns) {
    // We have 6 column inputs in the mockup UI
    for (let i = 1; i <= 6; i++) {
        const label = document.getElementById(`col-label-${i}`);
        const input = document.getElementById(`col-input-${i}`);
        
        if (i <= columns.length) {
            const colName = columns[i - 1];
            label.innerText = colName;
            input.placeholder = `Nhập giá trị cho ${colName}`;
            input.disabled = false;
            input.value = "";
            input.parentElement.style.opacity = "1";
        } else {
            label.innerText = `Cột ${i} (Không dùng)`;
            input.placeholder = "Không có cột";
            input.disabled = true;
            input.value = "";
            input.parentElement.style.opacity = "0.4";
        }
    }
}

async function loadTablePreview() {
    if (!selectedTable) return;
    const params = { ...getConnectionParams(), table_name: selectedTable };

    try {
        const response = await fetch("/api/db/fetch-rows", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(params)
        });

        if (!response.ok) {
            const err = await response.json();
            throw new Error(err.detail || "Không thể tải xem trước bảng.");
        }

        const data = await response.json();
        renderPreviewTable(data.rows);

    } catch (error) {
        console.error("Preview load error:", error);
    }
}

function renderPreviewTable(rows) {
    const headersEl = document.getElementById("db-preview-headers");
    const bodyEl = document.getElementById("db-preview-body");
    
    headersEl.innerHTML = "";
    bodyEl.innerHTML = "";

    if (!rows || rows.length === 0) {
        headersEl.innerHTML = `<th style="text-align: center; color: #a0aec0;">Bảng trống hoặc chưa có hàng nào.</th>`;
        return;
    }

    // Get all column names from first record
    const columns = Object.keys(rows[0]);
    
    // Render headers
    columns.forEach(col => {
        const th = document.createElement("th");
        th.innerText = col;
        headersEl.appendChild(th);
    });

    // Render rows
    rows.forEach(row => {
        const tr = document.createElement("tr");
        columns.forEach(col => {
            const td = document.createElement("td");
            td.innerText = row[col] !== null ? row[col] : "NULL";
            tr.appendChild(td);
        });
        bodyEl.appendChild(tr);
    });
}

async function insertTableRow() {
    if (!selectedTable) {
        alert("Vui lòng kết nối database và chọn bảng trước khi thêm hàng!");
        return;
    }

    // Build row data based on active columns mapping
    const rowData = {};
    let hasValues = false;

    for (let i = 1; i <= 6; i++) {
        if (i <= currentColumns.length) {
            const colName = currentColumns[i - 1];
            const value = document.getElementById(`col-input-${i}`).value.trim();
            if (value !== "") {
                rowData[colName] = value;
                hasValues = true;
            }
        }
    }

    if (!hasValues) {
        alert("Vui lòng nhập ít nhất một giá trị cột để thêm!");
        return;
    }

    const params = {
        ...getConnectionParams(),
        table_name: selectedTable,
        row_data: rowData
    };

    try {
        const response = await fetch("/api/db/insert-row", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(params)
        });

        if (!response.ok) {
            const err = await response.json();
            throw new Error(err.detail || "Không thể thêm hàng.");
        }

        const data = await response.json();
        alert(data.message);

        // Reset inputs
        for (let i = 1; i <= 6; i++) {
            document.getElementById(`col-input-${i}`).value = "";
        }

        // Reload data
        loadTablePreview();

    } catch (error) {
        console.error("Insert row error:", error);
        alert(error.message);
    }
}
