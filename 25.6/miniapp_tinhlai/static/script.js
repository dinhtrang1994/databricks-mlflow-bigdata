let growthChartInstance = null;

document.addEventListener("DOMContentLoaded", () => {
    const principalInput = document.getElementById("principal-input");
    
    // Format currency preview on input
    principalInput.addEventListener("input", (e) => {
        let value = e.target.value.replace(/[^0-9]/g, "");
        if (value) {
            e.target.value = formatNumber(value);
            document.getElementById("principal-formatted").innerText = formatCurrency(value);
        } else {
            e.target.value = "";
            document.getElementById("principal-formatted").innerText = "0 ₫";
        }
    });

    // Run first calculation on load with defaults
    toggleMethodFields();
});

function formatNumber(numStr) {
    return numStr.replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

function formatCurrency(val) {
    const number = parseFloat(val);
    if (isNaN(number)) return "0 ₫";
    return number.toLocaleString('vi-VN') + " ₫";
}

function parseFormattedNumber(val) {
    return parseFloat(val.replace(/,/g, "")) || 0;
}

function toggleMethodFields() {
    const method = document.getElementById("interest-method").value;
    const freqGroup = document.getElementById("compound-frequency-group");
    
    if (method === "lai_don") {
        freqGroup.style.display = "none";
    } else {
        freqGroup.style.display = "block";
    }
}

async function calculateInterest() {
    const method = document.getElementById("interest-method").value;
    const principalRaw = document.getElementById("principal-input").value;
    const principal = parseFormattedNumber(principalRaw);
    const rate = parseFloat(document.getElementById("interest-rate").value);
    const duration = parseFloat(document.getElementById("duration-input").value);
    const durationUnit = document.getElementById("duration-unit").value;
    const compoundFrequency = parseInt(document.getElementById("compound-frequency").value);

    if (!principal || principal <= 0) {
        alert("Vui lòng nhập số tiền gửi hợp lệ.");
        return;
    }
    if (isNaN(rate) || rate < 0) {
        alert("Vui lòng nhập lãi suất hợp lệ.");
        return;
    }
    if (!duration || duration <= 0) {
        alert("Vui lòng nhập kì hạn gửi hợp lệ.");
        return;
    }

    const payload = {
        method,
        principal,
        rate,
        duration,
        duration_unit: durationUnit,
        compound_frequency: compoundFrequency
    };

    try {
        const response = await fetch("/api/calculate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            const err = await response.json();
            throw new Error(err.detail || "Đã xảy ra lỗi trong quá trình tính toán.");
        }

        const data = await response.json();
        displayResults(data, durationUnit);

    } catch (error) {
        console.error("Calculation error:", error);
        alert(error.message);
    }
}

function displayResults(data, unit) {
    document.getElementById("res-principal").innerText = formatCurrency(data.principal.toString());
    document.getElementById("res-interest").innerText = formatCurrency(data.interest.toString());
    document.getElementById("res-total").innerText = formatCurrency(data.total.toString());
    
    document.getElementById("applied-formula").innerText = data.formula;
    document.getElementById("formula-desc").innerHTML = `<i class="fa-solid fa-circle-info"></i> ${data.formula_desc}`;

    const tableBody = document.querySelector("#schedule-table tbody");
    tableBody.innerHTML = "";
    
    let labels = [];
    let principalData = [];
    let accumulatedInterestData = [];

    const unitLabelMap = {
        tuan: "Tuần",
        thang: "Tháng",
        quy: "Quý",
        nam: "Năm"
    };
    const currentUnitLabel = unitLabelMap[unit] || "Kỳ";

    if (data.schedule.length === 0) {
        tableBody.innerHTML = `<tr><td colspan="5" style="text-align: center; color: #a0aec0; padding: 2rem;">Không có lịch phân bổ cho kỳ hạn đã chọn.</td></tr>`;
        return;
    }

    data.schedule.forEach(row => {
        const tr = document.createElement("tr");
        tr.innerHTML = `
            <td>${currentUnitLabel} ${row.period}</td>
            <td>${formatCurrency(row.start_balance)}</td>
            <td class="text-green">+${formatCurrency(row.interest_earned)}</td>
            <td>${formatCurrency(row.end_balance)}</td>
            <td>${formatCurrency(row.accumulated_interest)}</td>
        `;
        tableBody.appendChild(tr);

        labels.push(`${currentUnitLabel} ${row.period}`);
        principalData.push(data.principal);
        accumulatedInterestData.push(row.accumulated_interest);
    });

    plotChart(labels, principalData, accumulatedInterestData);
}

function plotChart(labels, principalData, interestData) {
    const ctx = document.getElementById("growthChart").getContext("2d");
    
    if (growthChartInstance) {
        growthChartInstance.destroy();
    }

    growthChartInstance = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: labels,
            datasets: [
                {
                    label: 'Vốn gốc ban đầu',
                    data: principalData,
                    backgroundColor: 'rgba(59, 130, 246, 0.4)',
                    borderColor: '#3b82f6',
                    borderWidth: 1.5,
                    stack: 'Stack 0',
                },
                {
                    label: 'Lãi tích lũy',
                    data: interestData,
                    backgroundColor: 'rgba(16, 185, 129, 0.6)',
                    borderColor: '#10b981',
                    borderWidth: 1.5,
                    stack: 'Stack 0',
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    position: 'top',
                    labels: {
                        color: '#f3f4f6',
                        font: {
                            family: 'Outfit'
                        }
                    }
                },
                tooltip: {
                    callbacks: {
                        label: function(context) {
                            let label = context.dataset.label || '';
                            if (label) {
                                label += ': ';
                            }
                            if (context.parsed.y !== null) {
                                label += new Intl.NumberFormat('vi-VN', { style: 'currency', currency: 'VND' }).format(context.parsed.y);
                            }
                            return label;
                        }
                    }
                }
            },
            scales: {
                x: {
                    stacked: true,
                    grid: {
                        color: 'rgba(75, 85, 99, 0.2)'
                    },
                    ticks: {
                        color: '#9ca3af'
                    }
                },
                y: {
                    stacked: true,
                    grid: {
                        color: 'rgba(75, 85, 99, 0.2)'
                    },
                    ticks: {
                        color: '#9ca3af',
                        callback: function(value) {
                            return (value / 1e6).toLocaleString() + "M";
                        }
                    }
                }
            }
        }
    });
}
