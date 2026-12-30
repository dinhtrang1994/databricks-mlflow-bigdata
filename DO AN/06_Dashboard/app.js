/**
 * Samsung Electronics SCM Control Tower - Late Delivery Risk Analytics Dashboard
 * JavaScript Core Engine • Samsung One UI Clean Light Theme
 * Chart.js Light Optimization, Preset Scenarios, Dual-Mode Engine (FastAPI & Offline LocalStorage)
 */

// Global State
let currentPrediction = null;
let allTrackedShipments = [];
let allGoldShipments = [];
let currentTrackedFilter = 'ALL';
let currentGoldFilter = 'ALL';
let currentGoldFacility = 'ALL';
let isBackendConnected = false;

// Dữ liệu mẫu chuẩn bị sẵn (Khởi tạo offline khi chạy qua file://)
const INITIAL_TRACKED_SHIPMENTS = [
  {
    id: 1,
    tracking_code: "SS-2026-90421",
    product: "Samsung 3nm Exynos SoC Wafer Box",
    facility: "Samsung Austin Semiconductor (Mỹ)",
    destination: "East Asia",
    mode: "Air Express (Direct Cargo)",
    carrier: "Samsung SDS Cello",
    order_value: 485200.0,
    risk_score: 18.5,
    status: "AN TOÀN",
    recommendation: "Duy trì hành trình hiện tại",
    action_taken: "Đã điều phối luồng xanh",
    created_at: "2026-10-22 14:15"
  },
  {
    id: 2,
    tracking_code: "SS-2026-90422",
    product: "Galaxy S26 Ultra 1TB",
    facility: "SEVT Thái Nguyên Complex (Việt Nam)",
    destination: "North America",
    mode: "Ocean Container FCL",
    carrier: "FedEx Supply Chain",
    order_value: 420000.0,
    risk_score: 98.8,
    status: "RỦI RO CAO",
    recommendation: "Nâng hạng Air Express khẩn cấp & Cảnh báo SLA 48h",
    action_taken: "Chờ can thiệp",
    created_at: "2026-10-22 14:20"
  },
  {
    id: 3,
    tracking_code: "SS-2026-90423",
    product: "Galaxy Z Fold7 1TB",
    facility: "SEV Bắc Ninh Complex (Việt Nam)",
    destination: "Western Europe",
    mode: "Air Standard (Consolidated)",
    carrier: "DHL Global Forwarding",
    order_value: 375000.0,
    risk_score: 84.2,
    status: "RỦI RO CAO",
    recommendation: "Cảnh báo đối tác trước 48h tránh phạt vi phạm SLA",
    action_taken: "Chờ can thiệp",
    created_at: "2026-10-22 14:25"
  },
  {
    id: 4,
    tracking_code: "SS-2026-90424",
    product: "Neo QLED 8K Smart TV 75 inch",
    facility: "SEHC TP. Hồ Chí Minh High-Tech Park",
    destination: "Southeast Asia",
    mode: "Cross-Border High-Speed Trucking",
    carrier: "CJ Logistics Global",
    order_value: 128000.0,
    risk_score: 32.4,
    status: "AN TOÀN",
    recommendation: "Duy trì thông quan đường bộ",
    action_taken: "Đang vận chuyển",
    created_at: "2026-10-22 14:30"
  },
  {
    id: 5,
    tracking_code: "SS-2026-90425",
    product: "Enterprise NVMe SSD 16TB",
    facility: "Samsung Gumi Smart City (Hàn Quốc)",
    destination: "North America",
    mode: "Ocean Container FCL",
    carrier: "UPS Supply Chain Solutions",
    order_value: 460000.0,
    risk_score: 91.5,
    status: "RỦI RO CAO",
    recommendation: "Kích hoạt kho đệm vệ tinh tại Los Angeles Hub",
    action_taken: "Chờ can thiệp",
    created_at: "2026-10-22 14:35"
  }
];

const INITIAL_GOLD_SHIPMENTS = [
  {
    shipment_id: "SEC-GOLD-00101",
    product_name: "Samsung 3nm Exynos SoC Wafer Box",
    category: "Semiconductor Wafer",
    origin_facility: "Samsung Austin Semiconductor (Mỹ)",
    destination_market: "East Asia",
    shipping_mode: "Air Express (Direct Cargo)",
    carrier: "Samsung SDS Cello",
    order_value_usd: 495000.0,
    distance_km: 11200.0,
    scheduled_days: 3,
    congestion_index: 0.25,
    iot_shock: 0,
    iot_temp: 0,
    risk_score: 16.8,
    risk_level: "AN TOÀN",
    action_status: "Đang vận chuyển ưu tiên"
  },
  {
    shipment_id: "SEC-GOLD-00102",
    product_name: "Samsung 3nm Exynos SoC Wafer Box",
    category: "Semiconductor Wafer",
    origin_facility: "Samsung Austin Semiconductor (Mỹ)",
    destination_market: "North America",
    shipping_mode: "Ocean Container FCL",
    carrier: "FedEx Supply Chain",
    order_value_usd: 482000.0,
    distance_km: 8900.0,
    scheduled_days: 24,
    congestion_index: 0.88,
    iot_shock: 1,
    iot_temp: 0,
    risk_score: 96.5,
    risk_level: "RỦI RO CAO",
    action_status: "Cần điều chuyển khẩn"
  },
  {
    shipment_id: "SEC-GOLD-00103",
    product_name: "Galaxy S26 Ultra 1TB Flagship",
    category: "Flagship Smartphone",
    origin_facility: "SEVT Thái Nguyên Complex (Việt Nam)",
    destination_market: "North America",
    shipping_mode: "Ocean Container FCL",
    carrier: "FedEx Supply Chain",
    order_value_usd: 445000.0,
    distance_km: 13450.0,
    scheduled_days: 28,
    congestion_index: 0.92,
    iot_shock: 1,
    iot_temp: 1,
    risk_score: 98.4,
    risk_level: "RỦI RO CAO",
    action_status: "Chờ nâng hạng bay"
  },
  {
    shipment_id: "SEC-GOLD-00104",
    product_name: "Galaxy S26 Ultra 1TB Flagship",
    category: "Flagship Smartphone",
    origin_facility: "SEVT Thái Nguyên Complex (Việt Nam)",
    destination_market: "Western Europe",
    shipping_mode: "Air Standard (Consolidated)",
    carrier: "DHL Global Forwarding",
    order_value_usd: 412000.0,
    distance_km: 10200.0,
    scheduled_days: 8,
    congestion_index: 0.78,
    iot_shock: 1,
    iot_temp: 0,
    risk_score: 94.6,
    risk_level: "RỦI RO CAO",
    action_status: "Cảnh báo SLA B2B"
  },
  {
    shipment_id: "SEC-GOLD-00105",
    product_name: "Galaxy Z Fold7 1TB Foldable",
    category: "Foldable Smartphone",
    origin_facility: "SEV Bắc Ninh Complex (Việt Nam)",
    destination_market: "Western Europe",
    shipping_mode: "Air Standard (Consolidated)",
    carrier: "DHL Global Forwarding",
    order_value_usd: 389000.0,
    distance_km: 9950.0,
    scheduled_days: 7,
    congestion_index: 0.85,
    iot_shock: 0,
    iot_temp: 1,
    risk_score: 88.2,
    risk_level: "RỦI RO CAO",
    action_status: "Cảnh báo SLA B2B"
  },
  {
    shipment_id: "SEC-GOLD-00106",
    product_name: "Galaxy Z Fold7 1TB Foldable",
    category: "Foldable Smartphone",
    origin_facility: "SEV Bắc Ninh Complex (Việt Nam)",
    destination_market: "East Asia",
    shipping_mode: "Air Express (Direct Cargo)",
    carrier: "Samsung SDS Cello",
    order_value_usd: 365000.0,
    distance_km: 3100.0,
    scheduled_days: 2,
    congestion_index: 0.30,
    iot_shock: 0,
    iot_temp: 0,
    risk_score: 21.4,
    risk_level: "AN TOÀN",
    action_status: "Đã thông quan"
  },
  {
    shipment_id: "SEC-GOLD-00107",
    product_name: "Enterprise NVMe SSD 16TB",
    category: "Storage Module",
    origin_facility: "Samsung Gumi Smart City (Hàn Quốc)",
    destination_market: "North America",
    shipping_mode: "Ocean Container FCL",
    carrier: "UPS Supply Chain Solutions",
    order_value_usd: 478000.0,
    distance_km: 10800.0,
    scheduled_days: 25,
    congestion_index: 0.81,
    iot_shock: 1,
    iot_temp: 0,
    risk_score: 93.8,
    risk_level: "RỦI RO CAO",
    action_status: "Kích hoạt kho đệm"
  },
  {
    shipment_id: "SEC-GOLD-00108",
    product_name: "Enterprise NVMe SSD 16TB",
    category: "Storage Module",
    origin_facility: "Samsung Gumi Smart City (Hàn Quốc)",
    destination_market: "Australia & New Zealand",
    shipping_mode: "Air Express (Direct Cargo)",
    carrier: "Samsung SDS Cello",
    order_value_usd: 420000.0,
    distance_km: 8400.0,
    scheduled_days: 4,
    congestion_index: 0.35,
    iot_shock: 0,
    iot_temp: 0,
    risk_score: 26.5,
    risk_level: "AN TOÀN",
    action_status: "Đang vận chuyển"
  },
  {
    shipment_id: "SEC-GOLD-00109",
    product_name: "Neo QLED 8K Smart TV 75 inch",
    category: "Display Device",
    origin_facility: "SEHC TP. Hồ Chí Minh High-Tech Park",
    destination_market: "North America",
    shipping_mode: "Ocean Container FCL",
    carrier: "CJ Logistics Global",
    order_value_usd: 295000.0,
    distance_km: 14100.0,
    scheduled_days: 32,
    congestion_index: 0.79,
    iot_shock: 1,
    iot_temp: 0,
    risk_score: 91.2,
    risk_level: "RỦI RO CAO",
    action_status: "Cần điều phối kho"
  },
  {
    shipment_id: "SEC-GOLD-00110",
    product_name: "Neo QLED 8K Smart TV 75 inch",
    category: "Display Device",
    origin_facility: "SEHC TP. Hồ Chí Minh High-Tech Park",
    destination_market: "Southeast Asia",
    shipping_mode: "Cross-Border High-Speed Trucking",
    carrier: "CJ Logistics Global",
    order_value_usd: 185000.0,
    distance_km: 1600.0,
    scheduled_days: 4,
    congestion_index: 0.40,
    iot_shock: 0,
    iot_temp: 0,
    risk_score: 34.2,
    risk_level: "AN TOÀN",
    action_status: "Đang trên đường bộ"
  }
];

// Document Ready Initialization
document.addEventListener('DOMContentLoaded', async () => {
  initTabs();
  initSliders();
  initPresets();
  initSimulator();
  initTrackerTable();
  initGoldTable();
  initPrintButton();
  initCharts();

  // Kiểm tra kết nối Backend và tải dữ liệu
  await checkBackendAndLoad();
});

// ==========================================================================
// 1. BACKEND CONNECTION DETECTOR & DATA LOADER
// ==========================================================================
async function checkBackendAndLoad() {
  const statusText = document.getElementById('systemStatusText');
  const isHttp = window.location.protocol.startsWith('http');

  if (isHttp) {
    try {
      const res = await fetch('/api/kpis', { signal: AbortSignal.timeout(1800) });
      if (res.ok) {
        isBackendConnected = true;
        if (statusText) {
          statusText.textContent = "🟢 CLOUD API READY";
          statusText.style.background = "#dcfce7";
          statusText.style.color = "#15803d";
          statusText.style.borderColor = "#bbf7d0";
        }
        await Promise.all([loadKpis(), loadShipments(), loadGoldShipments()]);
        return;
      }
    } catch (err) {
      isBackendConnected = false;
    }
  } else {
    isBackendConnected = false;
  }

  // Chuyển sang Standalone Offline Engine (LocalStorage)
  if (statusText) {
    statusText.textContent = "🟢 STANDALONE LOCAL";
    statusText.style.background = "#e0f2fe";
    statusText.style.color = "#0284c7";
    statusText.style.borderColor = "#bae6fd";
  }

  initLocalStorageData();
  renderTrackerTable();
  renderGoldTable();
  updateOfflineKpis();
}

function initLocalStorageData() {
  if (!localStorage.getItem('samsung_tracked_shipments')) {
    localStorage.setItem('samsung_tracked_shipments', JSON.stringify(INITIAL_TRACKED_SHIPMENTS));
  }
  allTrackedShipments = JSON.parse(localStorage.getItem('samsung_tracked_shipments'));

  if (!localStorage.getItem('samsung_gold_shipments')) {
    localStorage.setItem('samsung_gold_shipments', JSON.stringify(INITIAL_GOLD_SHIPMENTS));
  }
  allGoldShipments = JSON.parse(localStorage.getItem('samsung_gold_shipments'));
}

function updateOfflineKpis() {
  const highRisk = allTrackedShipments.filter(s => s.risk_score >= 65.0 && !s.status.includes('ĐÃ XỬ LÝ')).length;
  const countEl = document.getElementById('kpiTrackedCount');
  const subEl = document.getElementById('kpiHighRiskSub');

  if (countEl) countEl.textContent = `${allTrackedShipments.length} đơn`;
  if (subEl) subEl.textContent = `${highRisk} đơn rủi ro cao`;
}

// ==========================================================================
// 2. TAB NAVIGATION
// ==========================================================================
function initTabs() {
  const tabBtns = document.querySelectorAll('.tab-btn');
  const tabContents = document.querySelectorAll('.tab-content');

  tabBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      tabBtns.forEach(b => b.classList.remove('active'));
      tabContents.forEach(c => c.classList.remove('active'));

      btn.classList.add('active');
      const targetId = btn.getAttribute('data-tab');
      const targetContent = document.getElementById(targetId);
      if (targetContent) {
        targetContent.classList.add('active');
      }

      if (targetId === 'tab-local-tracker') {
        loadShipments();
      } else if (targetId === 'tab-gold-table') {
        loadGoldShipments();
      }
    });
  });
}

// ==========================================================================
// 3. SLIDERS & FORM PRESETS
// ==========================================================================
function initSliders() {
  const slider = document.getElementById('simCongestion');
  const label = document.getElementById('congestionVal');
  if (slider && label) {
    slider.addEventListener('input', (e) => {
      const val = parseFloat(e.target.value);
      let desc = 'Thấp';
      if (val >= 0.7) desc = 'Cao';
      else if (val >= 0.45) desc = 'TB';
      label.textContent = `${val.toFixed(2)} (${desc})`;
    });
  }

  const btnReset = document.getElementById('btnResetForm');
  if (btnReset) {
    btnReset.addEventListener('click', () => {
      document.getElementById('predictionForm').reset();
      const cong = document.getElementById('simCongestion');
      cong.value = 0.50;
      document.getElementById('congestionVal').textContent = '0.50 (TB)';
      showToast('Đã đặt lại thông số form');
      runPrediction(false);
    });
  }
}

function initPresets() {
  const btnHighRisk = document.getElementById('presetHighRisk');
  const btnSafe = document.getElementById('presetSafe');
  const btnCongestion = document.getElementById('presetCongestion');
  const btnRandom = document.getElementById('presetRandom');

  if (btnHighRisk) {
    btnHighRisk.addEventListener('click', () => {
      setFormValues({
        product: 'Galaxy S26 Ultra 1TB',
        facility: 'SEVT Thái Nguyên Complex (Việt Nam)',
        destination: 'North America',
        mode: 'Ocean Container FCL',
        carrier: 'FedEx Supply Chain',
        orderValue: 69950,
        congestion: 0.85,
        shock: true,
        temp: false
      });
      showToast('🚨 Kịch bản Rủi ro Cực cao');
      runPrediction(true);
    });
  }

  if (btnSafe) {
    btnSafe.addEventListener('click', () => {
      setFormValues({
        product: 'Samsung 3nm Exynos SoC Wafer Box',
        facility: 'Samsung Austin Semiconductor (Mỹ)',
        destination: 'East Asia',
        mode: 'Air Express (Direct Cargo)',
        carrier: 'Samsung SDS Cello',
        orderValue: 485000,
        congestion: 0.20,
        shock: false,
        temp: false
      });
      showToast('✅ Kịch bản An toàn Chuẩn');
      runPrediction(true);
    });
  }

  if (btnCongestion) {
    btnCongestion.addEventListener('click', () => {
      setFormValues({
        product: 'Galaxy Z Fold7 1TB',
        facility: 'SEV Bắc Ninh Complex (Việt Nam)',
        destination: 'Western Europe',
        mode: 'Air Standard (Consolidated)',
        carrier: 'DHL Global Forwarding',
        orderValue: 120000,
        congestion: 0.95,
        shock: false,
        temp: true
      });
      showToast('⚠️ Kịch bản Tắc nghẽn Cảng Hub');
      runPrediction(true);
    });
  }

  if (btnRandom) {
    btnRandom.addEventListener('click', () => {
      const products = [
        'Galaxy S26 Ultra 1TB', 'Galaxy Z Fold7 1TB',
        'Samsung 3nm Exynos SoC Wafer Box', 'Enterprise NVMe SSD 16TB',
        'Neo QLED 8K Smart TV 75 inch'
      ];
      const facilities = [
        'SEVT Thái Nguyên Complex (Việt Nam)', 'SEV Bắc Ninh Complex (Việt Nam)',
        'SEHC TP. Hồ Chí Minh High-Tech Park', 'Samsung Gumi Smart City (Hàn Quốc)',
        'Samsung Austin Semiconductor (Mỹ)'
      ];
      const destinations = [
        'North America', 'Western Europe', 'Australia & New Zealand',
        'Middle East', 'East Asia', 'Southeast Asia'
      ];
      const modes = [
        'Ocean Container FCL', 'Air Standard (Consolidated)',
        'Air Express (Direct Cargo)', 'Cross-Border High-Speed Trucking'
      ];
      const carriers = [
        'Samsung SDS Cello', 'DHL Global Forwarding',
        'FedEx Supply Chain', 'UPS Supply Chain Solutions', 'CJ Logistics Global'
      ];

      setFormValues({
        product: products[Math.floor(Math.random() * products.length)],
        facility: facilities[Math.floor(Math.random() * facilities.length)],
        destination: destinations[Math.floor(Math.random() * destinations.length)],
        mode: modes[Math.floor(Math.random() * modes.length)],
        carrier: carriers[Math.floor(Math.random() * carriers.length)],
        orderValue: Math.floor(Math.random() * 450000 + 10000),
        congestion: parseFloat((Math.random() * 0.8 + 0.15).toFixed(2)),
        shock: Math.random() > 0.6,
        temp: Math.random() > 0.7
      });
      showToast('🎲 Kịch bản ngẫu nhiên');
      runPrediction(true);
    });
  }
}

function setFormValues(data) {
  if (data.product) document.getElementById('simProduct').value = data.product;
  if (data.facility) document.getElementById('simFacility').value = data.facility;
  if (data.destination) document.getElementById('simDestination').value = data.destination;
  if (data.mode) document.getElementById('simMode').value = data.mode;
  if (data.carrier) document.getElementById('simCarrier').value = data.carrier;
  if (data.orderValue) document.getElementById('simOrderValue').value = data.orderValue;
  if (data.congestion !== undefined) {
    const slider = document.getElementById('simCongestion');
    slider.value = data.congestion;
    let desc = 'Thấp';
    if (data.congestion >= 0.7) desc = 'Cao';
    else if (data.congestion >= 0.45) desc = 'TB';
    document.getElementById('congestionVal').textContent = `${data.congestion.toFixed(2)} (${desc})`;
  }
  if (data.shock !== undefined) document.getElementById('simShock').checked = data.shock;
  if (data.temp !== undefined) document.getElementById('simTemp').checked = data.temp;
}

// ==========================================================================
// 4. PREDICTION INFERENCE ENGINE & VISUAL FEEDBACK
// ==========================================================================
function initSimulator() {
  const btnPredict = document.getElementById('btnPredict');
  const btnSave = document.getElementById('btnSaveToDb');

  if (btnPredict) {
    btnPredict.addEventListener('click', () => {
      runPrediction(true);
    });
  }

  if (btnSave) {
    btnSave.addEventListener('click', saveCurrentToDb);
  }

  runPrediction(false);
}

async function runPrediction(showNotice = true) {
  const btnPredict = document.getElementById('btnPredict');
  const gaugeCircle = document.getElementById('gaugeCircle');

  if (btnPredict) {
    btnPredict.disabled = true;
    btnPredict.innerHTML = '⏳ ĐANG SUY LUẬN...';
    btnPredict.style.opacity = '0.85';
  }

  if (gaugeCircle) {
    gaugeCircle.style.transform = 'scale(0.97)';
    gaugeCircle.style.opacity = '0.7';
  }

  const payload = {
    product: document.getElementById('simProduct').value,
    facility: document.getElementById('simFacility').value,
    destination: document.getElementById('simDestination').value,
    mode: document.getElementById('simMode').value,
    carrier: document.getElementById('simCarrier').value,
    order_value: parseFloat(document.getElementById('simOrderValue').value) || 50000.0,
    congestion_index: parseFloat(document.getElementById('simCongestion').value) || 0.5,
    iot_shock_alert: document.getElementById('simShock').checked ? 1 : 0,
    iot_temp_alert: document.getElementById('simTemp').checked ? 1 : 0
  };

  let result = null;

  if (isBackendConnected) {
    try {
      const res = await fetch('/api/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload)
      });
      if (res.ok) {
        result = await res.json();
      }
    } catch (err) {
      console.warn('Backend inference fallback');
    }
  }

  if (!result) {
    result = calculateFallbackRisk(payload);
  }

  setTimeout(() => {
    currentPrediction = result;
    renderPredictionResult(result);

    if (btnPredict) {
      btnPredict.disabled = false;
      btnPredict.innerHTML = '⚡ CHẠY DỰ BÁO AI';
      btnPredict.style.opacity = '1';
    }

    if (gaugeCircle) {
      gaugeCircle.style.transform = 'scale(1)';
      gaugeCircle.style.opacity = '1';
    }

    if (showNotice) {
      const statusText = result.prediction === 1 ? 'RỦI RO CAO' : 'AN TOÀN';
      showToast(`⚡ Xác suất trễ: ${result.late_risk_probability}% (${statusText})`);
    }
  }, 200);
}

function calculateFallbackRisk(p) {
  let score = 48.0;
  if (p.destination === 'North America') score += 18.0;
  else if (p.destination === 'Western Europe') score += 12.0;
  else if (p.destination === 'Australia & New Zealand') score += 6.0;
  else if (p.destination === 'Middle East') score += 2.0;
  else if (p.destination === 'East Asia') score -= 6.0;
  else if (p.destination === 'Southeast Asia') score -= 12.0;

  if (p.mode === 'Ocean Container FCL') score += 10.0;
  else if (p.mode === 'Air Standard (Consolidated)') score += 4.0;
  else if (p.mode === 'Cross-Border High-Speed Trucking') score += 2.0;
  else if (p.mode === 'Air Express (Direct Cargo)') score -= 8.0;

  score += (p.congestion_index - 0.5) * 24.0;
  if (p.iot_shock_alert === 1 && p.iot_temp_alert === 1) score += 38.0;
  else if (p.iot_shock_alert === 1) score += 35.0;
  else if (p.iot_temp_alert === 1) score += 3.0;

  score = Math.min(98.8, Math.max(8.5, score));
  const isLate = score >= 65.0;

  const recommendations = [];
  if (isLate) {
    recommendations.push("Nâng hạng sang Air Express Direct (giảm từ 28 ngày về 4 ngày)");
    recommendations.push("Cảnh báo đối tác B2B trước 48h để điều hòa tồn kho và miễn trừ phạt SLA");
    if (p.iot_shock_alert === 1) {
      recommendations.push("Kiểm định pin lithium IATA khẩn cấp tại trạm trung chuyển");
    } else {
      recommendations.push("Chuyển hướng qua kho đệm vệ tinh khu vực (Regional Buffer Hub)");
    }
  } else {
    recommendations.push("Duy trì hành trình hiện tại (Luồng xanh tiêu chuẩn)");
    recommendations.push("Giám sát GPS / RFID định vị qua hệ thống Cello");
  }

  return {
    shipment: p,
    late_risk_probability: parseFloat(score.toFixed(2)),
    prediction: isLate ? 1 : 0,
    status: isLate ? '⚠️ DANGER_LATE_RISK' : '✅ ON_TIME_SECURE',
    recommendations: recommendations
  };
}

let countUpInterval = null;
function animateGaugeValue(targetVal) {
  const gaugePct = document.getElementById('gaugePct');
  if (!gaugePct) return;

  if (countUpInterval) clearInterval(countUpInterval);

  let current = 0;
  const step = targetVal / 18;
  countUpInterval = setInterval(() => {
    current += step;
    if (current >= targetVal) {
      current = targetVal;
      clearInterval(countUpInterval);
    }
    gaugePct.textContent = `${current.toFixed(1)}%`;
  }, 12);
}

function renderPredictionResult(res) {
  const pct = res.late_risk_probability;
  const isDanger = res.prediction === 1;

  animateGaugeValue(pct);

  // Samsung One UI Light Gauge Circle
  const gaugeCircle = document.getElementById('gaugeCircle');
  let gaugeColor = '#16a34a'; // Xanh An toàn
  if (pct >= 65.0) gaugeColor = '#dc2626'; // Đỏ Nguy hiểm
  else if (pct >= 45.0) gaugeColor = '#d97706'; // Vàng Chú ý

  if (gaugeCircle) {
    gaugeCircle.style.background = `radial-gradient(circle, #ffffff 60%, transparent 62%), conic-gradient(${gaugeColor} 0% ${pct}%, #e2e8f0 ${pct}% 100%)`;
    gaugeCircle.style.boxShadow = `0 0 16px ${pct >= 65.0 ? 'rgba(220, 38, 38, 0.25)' : (pct >= 45.0 ? 'rgba(217, 119, 6, 0.25)' : 'rgba(22, 163, 74, 0.25)')}`;
  }

  // Status Banner
  const banner = document.getElementById('statusBanner');
  const bannerTitle = document.getElementById('bannerTitle');
  const bannerDesc = document.getElementById('bannerDesc');

  if (banner && bannerTitle && bannerDesc) {
    banner.className = `banner-box ${isDanger ? 'danger' : 'success'}`;
    bannerTitle.textContent = isDanger
      ? '⚠️ NGUY CƠ GIAO TRỄ HẠN CAO'
      : '✅ LÔ HÀNG ĐẠT CHUẨN ĐÚNG HẸN';
    bannerDesc.textContent = isDanger
      ? `Xác suất trễ ${pct}%. Cần can thiệp điều phối khẩn cấp để đảm bảo cam kết chất lượng SLA.`
      : `Xác suất trễ chỉ ${pct}%. Tuyến vận chuyển nằm trong dải kiểm soát an toàn tối ưu.`;
  }

  // Recommendations List
  const recList = document.getElementById('recommendationList');
  if (recList) {
    recList.innerHTML = '';
    res.recommendations.forEach(rec => {
      const li = document.createElement('li');
      if (rec.includes('Air Express') || rec.includes('Nâng hạng')) {
        li.innerHTML = `🚀 <strong>Nâng hạng:</strong> ${rec}`;
      } else if (rec.includes('B2B') || rec.includes('Cảnh báo')) {
        li.innerHTML = `📲 <strong>Cảnh báo B2B:</strong> ${rec}`;
      } else if (rec.includes('pin lithium') || rec.includes('IATA')) {
        li.innerHTML = `🔍 <strong>Kiểm định pin:</strong> ${rec}`;
      } else {
        li.innerHTML = `✅ <strong>Khuyến nghị:</strong> ${rec}`;
      }
      recList.appendChild(li);
    });
  }
}

// ==========================================================================
// 5. LOCAL SQLITE TRACKER (TAB 3)
// ==========================================================================
async function saveCurrentToDb() {
  if (!currentPrediction) {
    showToast('Vui lòng chạy dự báo trước khi lưu');
    return;
  }

  const p = currentPrediction.shipment;
  const isDanger = currentPrediction.prediction === 1;
  const trackingCode = `SS-2026-${Math.floor(10000 + Math.random() * 90000)}`;

  const newShipment = {
    tracking_code: trackingCode,
    product: p.product,
    facility: p.facility,
    destination: p.destination,
    mode: p.mode,
    carrier: p.carrier,
    order_value: p.order_value,
    risk_score: currentPrediction.late_risk_probability,
    status: isDanger ? 'RỦI RO CAO' : 'AN TOÀN',
    recommendation: currentPrediction.recommendations.join('; '),
    action_taken: 'Chờ can thiệp',
    created_at: new Date().toISOString().slice(0, 16).replace('T', ' ')
  };

  if (isBackendConnected) {
    try {
      const res = await fetch('/api/shipments', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(newShipment)
      });
      const data = await res.json();
      if (data.success) {
        showToast(`💾 Đã lưu vận đơn [${data.tracking_code}]!`);
        await loadShipments();
        await loadKpis();
        return;
      }
    } catch (err) {
      console.warn('Lưu LocalStorage');
    }
  }

  newShipment.id = Date.now();
  allTrackedShipments.unshift(newShipment);
  localStorage.setItem('samsung_tracked_shipments', JSON.stringify(allTrackedShipments));
  showToast(`💾 Đã lưu vận đơn [${trackingCode}]!`);
  renderTrackerTable();
  updateOfflineKpis();
}

function initTrackerTable() {
  const pills = document.querySelectorAll('#tab-local-tracker .btn-filter-pill');
  pills.forEach(pill => {
    pill.addEventListener('click', () => {
      pills.forEach(p => p.classList.remove('active'));
      pill.classList.add('active');
      currentTrackedFilter = pill.getAttribute('data-filter');
      renderTrackerTable();
    });
  });

  const searchInput = document.getElementById('trackerSearchInput');
  if (searchInput) {
    searchInput.addEventListener('input', () => {
      renderTrackerTable();
    });
  }

  const btnReload = document.getElementById('btnReloadDb');
  if (btnReload) {
    btnReload.addEventListener('click', async () => {
      await loadShipments();
      showToast('🔄 Đã làm mới Sổ Theo Dõi');
    });
  }

  const btnExport = document.getElementById('btnExportCsv');
  if (btnExport) {
    btnExport.addEventListener('click', () => {
      exportTrackedCsv();
    });
  }
}

async function loadShipments() {
  if (isBackendConnected) {
    try {
      const res = await fetch('/api/shipments');
      if (res.ok) {
        allTrackedShipments = await res.json();
        renderTrackerTable();
        return;
      }
    } catch (err) {
      console.warn('Offline LocalStorage');
    }
  }

  initLocalStorageData();
  renderTrackerTable();
  updateOfflineKpis();
}

function renderTrackerTable() {
  const tbody = document.getElementById('trackerTableBody');
  if (!tbody) return;
  tbody.innerHTML = '';

  const query = (document.getElementById('trackerSearchInput')?.value || '').toLowerCase().trim();

  let filtered = allTrackedShipments;
  if (currentTrackedFilter === 'DANGER') {
    filtered = filtered.filter(s => s.risk_score >= 65.0 && !s.status.includes('ĐÃ XỬ LÝ'));
  } else if (currentTrackedFilter === 'SAFE') {
    filtered = filtered.filter(s => s.risk_score < 65.0 || s.status.includes('ĐÃ XỬ LÝ'));
  }

  if (query) {
    filtered = filtered.filter(s =>
      (s.tracking_code || '').toLowerCase().includes(query) ||
      (s.product || '').toLowerCase().includes(query) ||
      (s.facility || '').toLowerCase().includes(query) ||
      (s.destination || '').toLowerCase().includes(query)
    );
  }

  if (filtered.length === 0) {
    tbody.innerHTML = `<tr><td colspan="11" style="text-align: center; padding: 20px; color: var(--text-muted);">Không tìm thấy vận đơn nào phù hợp.</td></tr>`;
    return;
  }

  filtered.forEach(s => {
    const tr = document.createElement('tr');
    const isLate = s.risk_score >= 65.0 && !s.status.includes('ĐÃ XỬ LÝ');
    const isResolved = s.status.includes('ĐÃ XỬ LÝ');

    let badgeClass = 'danger';
    if (isResolved || !isLate) badgeClass = 'success';

    tr.innerHTML = `
      <td><strong>${s.tracking_code || 'SS-2026-N/A'}</strong></td>
      <td style="color: #0f172a; font-weight: 600;">${s.product}</td>
      <td>${s.facility}</td>
      <td>${s.destination}</td>
      <td>${s.mode}</td>
      <td>${s.carrier}</td>
      <td style="font-weight: 700; color: var(--samsung-blue);">$${Number(s.order_value).toLocaleString('en-US')}</td>
      <td><span class="status-badge ${badgeClass}">${s.risk_score}%</span></td>
      <td><span class="status-badge ${badgeClass}">${s.status}</span></td>
      <td style="font-size: 0.74rem; color: var(--text-sub);">${s.action_taken || 'Đang giám sát'}</td>
      <td style="text-align: center; white-space: nowrap;">
        ${isLate ? `<button type="button" class="btn-action-resolve" onclick="resolveShipmentAction(${s.id})">⚡ Cứu Đơn</button>` : ''}
        <button type="button" class="btn-action-delete" onclick="deleteShipmentAction(${s.id})">🗑️</button>
      </td>
    `;
    tbody.appendChild(tr);
  });
}

async function resolveShipmentAction(id) {
  if (isBackendConnected) {
    try {
      const res = await fetch(`/api/shipments/${id}/resolve`, { method: 'POST' });
      const data = await res.json();
      if (data.success) {
        showToast(`⚡ ${data.message}`);
        await loadShipments();
        await loadKpis();
        return;
      }
    } catch (err) {
      console.warn('API resolve error');
    }
  }

  const item = allTrackedShipments.find(s => s.id === id);
  if (item) {
    item.status = 'ĐÃ XỬ LÝ (AN TOÀN)';
    item.action_taken = 'Đã chuyển Air Express & Kích hoạt SLA';
    localStorage.setItem('samsung_tracked_shipments', JSON.stringify(allTrackedShipments));
    showToast(`⚡ Đơn [${item.tracking_code}] đã được giải cứu!`);
    renderTrackerTable();
    updateOfflineKpis();
  }
}

async function deleteShipmentAction(id) {
  if (!confirm('Bạn có chắc muốn xóa vận đơn này?')) return;

  if (isBackendConnected) {
    try {
      const res = await fetch(`/api/shipments/${id}`, { method: 'DELETE' });
      const data = await res.json();
      if (data.success) {
        showToast(`🗑️ ${data.message}`);
        await loadShipments();
        await loadKpis();
        return;
      }
    } catch (err) {
      console.warn('API delete error');
    }
  }

  allTrackedShipments = allTrackedShipments.filter(s => s.id !== id);
  localStorage.setItem('samsung_tracked_shipments', JSON.stringify(allTrackedShipments));
  showToast('🗑️ Đã xóa vận đơn');
  renderTrackerTable();
  updateOfflineKpis();
}

function exportTrackedCsv() {
  if (isBackendConnected) {
    window.location.href = '/api/export/csv';
    showToast('📥 Đang tải file CSV...');
    return;
  }

  let csvContent = '\uFEFFMã Vận Đơn,Sản Phẩm,Cơ Sở Xuất Xưởng,Thị Trường Đến,Phương Thức,Hãng 3PL,Giá Trị (USD),Xác Suất Trễ (%),Trạng Thái,Hành Động,Thời Gian\n';
  allTrackedShipments.forEach(s => {
    csvContent += `"${s.tracking_code}","${s.product}","${s.facility}","${s.destination}","${s.mode}","${s.carrier}",${s.order_value},${s.risk_score},"${s.status}","${s.action_taken}","${s.created_at}"\n`;
  });

  downloadCsvBlob(csvContent, 'samsung_scm_late_risk_tracking.csv');
  showToast('📥 Đã tải file CSV Sổ Theo Dõi');
}

// ==========================================================================
// 6. GOLD DELTA TABLE (TAB 2)
// ==========================================================================
function initGoldTable() {
  const facFilter = document.getElementById('goldFacilityFilter');
  if (facFilter) {
    facFilter.addEventListener('change', (e) => {
      currentGoldFacility = e.target.value;
      renderGoldTable();
    });
  }

  const pills = document.querySelectorAll('[data-gold-filter]');
  pills.forEach(pill => {
    pill.addEventListener('click', () => {
      pills.forEach(p => p.classList.remove('active'));
      pill.classList.add('active');
      currentGoldFilter = pill.getAttribute('data-gold-filter');
      renderGoldTable();
    });
  });

  const searchInput = document.getElementById('goldSearchInput');
  if (searchInput) {
    searchInput.addEventListener('input', () => {
      renderGoldTable();
    });
  }

  const btnReload = document.getElementById('btnReloadGold');
  if (btnReload) {
    btnReload.addEventListener('click', async () => {
      await loadGoldShipments();
      showToast('🔄 Đã làm mới Gold Delta Table');
    });
  }

  const btnExport = document.getElementById('btnExportGoldCsv');
  if (btnExport) {
    btnExport.addEventListener('click', () => {
      exportGoldCsv();
    });
  }
}

async function loadGoldShipments() {
  if (isBackendConnected) {
    try {
      const res = await fetch('/api/gold-shipments');
      if (res.ok) {
        allGoldShipments = await res.json();
        renderGoldTable();
        return;
      }
    } catch (err) {
      console.warn('API Gold load error');
    }
  }

  initLocalStorageData();
  renderGoldTable();
}

function renderGoldTable() {
  const tbody = document.getElementById('goldTableBody');
  if (!tbody) return;
  tbody.innerHTML = '';

  const query = (document.getElementById('goldSearchInput')?.value || '').toLowerCase().trim();

  let filtered = allGoldShipments;

  if (currentGoldFacility && currentGoldFacility !== 'ALL') {
    filtered = filtered.filter(g => (g.origin_facility || '').includes(currentGoldFacility));
  }

  if (currentGoldFilter && currentGoldFilter !== 'ALL') {
    filtered = filtered.filter(g => g.risk_level === currentGoldFilter);
  }

  if (query) {
    filtered = filtered.filter(g =>
      (g.shipment_id || '').toLowerCase().includes(query) ||
      (g.product_name || '').toLowerCase().includes(query) ||
      (g.origin_facility || '').toLowerCase().includes(query) ||
      (g.destination_market || '').toLowerCase().includes(query)
    );
  }

  if (filtered.length === 0) {
    tbody.innerHTML = `<tr><td colspan="13" style="text-align: center; padding: 20px; color: var(--text-muted);">Không có lô hàng Gold nào thỏa mãn.</td></tr>`;
    return;
  }

  filtered.forEach(g => {
    const tr = document.createElement('tr');
    const isLate = g.risk_level === 'RỦI RO CAO';
    const isResolved = g.risk_level === 'ĐÃ XỬ LÝ';

    let badgeClass = 'danger';
    if (isResolved || !isLate) badgeClass = 'success';

    tr.innerHTML = `
      <td><strong>${g.shipment_id}</strong></td>
      <td style="color: #0f172a; font-weight: 600;">${g.product_name}</td>
      <td>${g.origin_facility}</td>
      <td>${g.destination_market}</td>
      <td>${g.shipping_mode}</td>
      <td>${g.carrier}</td>
      <td style="font-weight: 700; color: var(--samsung-blue);">$${Number(g.order_value_usd).toLocaleString('en-US')}</td>
      <td>${Number(g.distance_km).toLocaleString('en-US')} km</td>
      <td>${g.scheduled_days} ngày</td>
      <td><span class="status-badge ${badgeClass}">${g.risk_score}%</span></td>
      <td><span class="status-badge ${badgeClass}">${g.risk_level}</span></td>
      <td style="font-size: 0.74rem; color: var(--text-sub);">${g.action_status}</td>
      <td style="text-align: center; white-space: nowrap;">
        ${isLate ? `<button type="button" class="btn-action-resolve" onclick="resolveGoldAction('${g.shipment_id}')">⚡ Điều Phối Khẩn</button>` : `<span style="color: #16a34a; font-size: 0.74rem; font-weight: 600;">✓ Ổn định</span>`}
      </td>
    `;
    tbody.appendChild(tr);
  });
}

async function resolveGoldAction(shipmentId) {
  if (isBackendConnected) {
    try {
      const res = await fetch(`/api/gold-shipments/${shipmentId}/resolve`, { method: 'POST' });
      const data = await res.json();
      if (data.success) {
        showToast(`⚡ ${data.message}`);
        await loadGoldShipments();
        return;
      }
    } catch (err) {
      console.warn('API resolve gold error');
    }
  }

  const item = allGoldShipments.find(g => g.shipment_id === shipmentId);
  if (item) {
    item.risk_level = 'ĐÃ XỬ LÝ';
    item.action_status = 'Đã chuyển Air Priority & Kích hoạt SLA';
    localStorage.setItem('samsung_gold_shipments', JSON.stringify(allGoldShipments));
    showToast(`⚡ Lô hàng [${shipmentId}] đã được điều phối khẩn!`);
    renderGoldTable();
  }
}

function exportGoldCsv() {
  if (isBackendConnected) {
    window.location.href = '/api/export/gold-csv';
    showToast('📥 Đang tải file CSV Gold Table...');
    return;
  }

  let csvContent = '\uFEFFMã Lô Hàng Gold,Tên Sản Phẩm,Danh Mục,Cơ Sở Xuất Xưởng,Thị Trường Đích,Phương Thức,Hãng 3PL,Giá Trị (USD),Cự Ly (KM),SLA Cam Kết (Ngày),Xác Suất Trễ (%),Mức Độ Rủi Ro,Trạng Thái\n';
  allGoldShipments.forEach(g => {
    csvContent += `"${g.shipment_id}","${g.product_name}","${g.category}","${g.origin_facility}","${g.destination_market}","${g.shipping_mode}","${g.carrier}",${g.order_value_usd},${g.distance_km},${g.scheduled_days},${g.risk_score},"${g.risk_level}","${g.action_status}"\n`;
  });

  downloadCsvBlob(csvContent, 'samsung_gold_delta_high_value_shipments.csv');
  showToast('📥 Đã xuất file CSV Gold Delta Table');
}

// ==========================================================================
// 7. LOAD KPIS FROM BACKEND
// ==========================================================================
async function loadKpis() {
  try {
    const res = await fetch('/api/kpis');
    if (res.ok) {
      const data = await res.json();
      const countEl = document.getElementById('kpiTrackedCount');
      const subEl = document.getElementById('kpiHighRiskSub');

      if (countEl && data.local_tracked_count !== undefined) {
        countEl.textContent = `${data.local_tracked_count} đơn`;
      }
      if (subEl && data.local_high_risk_count !== undefined) {
        subEl.textContent = `${data.local_high_risk_count} đơn rủi ro cao`;
      }
    }
  } catch (err) {
    updateOfflineKpis();
  }
}

// ==========================================================================
// 8. PRINT BUTTON & HELPER UTILITIES
// ==========================================================================
function initPrintButton() {
  const btnPrint = document.getElementById('btnPrintReport');
  if (btnPrint) {
    btnPrint.addEventListener('click', () => {
      window.print();
    });
  }
}

function downloadCsvBlob(content, filename) {
  const blob = new Blob([content], { type: 'text/csv;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.setAttribute('download', filename);
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
}

let toastTimer = null;
function showToast(message) {
  const toast = document.getElementById('toastNotice');
  if (!toast) return;

  toast.textContent = message;
  toast.classList.add('show');

  if (toastTimer) clearTimeout(toastTimer);
  toastTimer = setTimeout(() => {
    toast.classList.remove('show');
  }, 3000);
}

window.resolveShipmentAction = resolveShipmentAction;
window.deleteShipmentAction = deleteShipmentAction;
window.resolveGoldAction = resolveGoldAction;

// ==========================================================================
// 9. CHART.JS VISUALIZATIONS (LIGHT THEME OPTIMIZED)
// ==========================================================================
function initCharts() {
  // Chart 1: Shipping Mode
  const ctxMode = document.getElementById('chartShippingMode');
  if (ctxMode) {
    new Chart(ctxMode, {
      type: 'bar',
      data: {
        labels: ['Air Standard', 'Trucking', 'Ocean FCL', 'Air Express'],
        datasets: [{
          label: 'Tỷ lệ giao trễ (%)',
          data: [57.98, 57.87, 57.82, 57.69],
          backgroundColor: ['#dc2626', '#ea580c', '#034EA2', '#16a34a'],
          borderColor: '#ffffff',
          borderWidth: 1.5,
          borderRadius: 6,
          barPercentage: 0.52
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false },
          tooltip: {
            backgroundColor: '#0f172a',
            borderColor: '#034EA2',
            borderWidth: 1,
            titleColor: '#ffffff',
            bodyColor: '#93c5fd',
            callbacks: {
              label: (context) => ` Tỷ lệ trễ: ${context.parsed.y}%`
            }
          }
        },
        scales: {
          y: {
            min: 0,
            max: 75,
            ticks: { color: '#64748b', font: { size: 10 }, callback: v => v + '%' },
            grid: { color: '#e2e8f0' }
          },
          x: {
            ticks: { color: '#0f172a', font: { weight: '600', size: 10 } },
            grid: { display: false }
          }
        }
      }
    });
  }

  // Chart 2: Destination Risk Ranking (Window Function DENSE_RANK)
  const ctxMarkets = document.getElementById('chartMarkets');
  if (ctxMarkets) {
    new Chart(ctxMarkets, {
      type: 'bar',
      data: {
        labels: [
          'Hạng 1: Bắc Mỹ',
          'Hạng 2: Tây Âu',
          'Hạng 3: Châu Đại Dương',
          'Hạng 4: Trung Đông',
          'Hạng 5: Đông Á',
          'Hạng 6: Đông Nam Á'
        ],
        datasets: [{
          label: 'Tỷ lệ trễ bình quân (%)',
          data: [70.05, 61.87, 55.50, 51.98, 43.48, 38.70],
          backgroundColor: ['#dc2626', '#ea580c', '#f59e0b', '#0284c7', '#034EA2', '#16a34a'],
          borderRadius: 5,
          barPercentage: 0.6
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        indexAxis: 'y',
        plugins: {
          legend: { display: false },
          tooltip: {
            backgroundColor: '#0f172a',
            borderColor: '#0072de',
            borderWidth: 1,
            callbacks: {
              label: (context) => ` Tỷ lệ trễ: ${context.parsed.x}%`
            }
          }
        },
        scales: {
          x: {
            min: 0,
            max: 85,
            ticks: { color: '#64748b', font: { size: 10 }, callback: v => v + '%' },
            grid: { color: '#e2e8f0' }
          },
          y: {
            ticks: { color: '#0f172a', font: { weight: '600', size: 10 } },
            grid: { display: false }
          }
        }
      }
    });
  }

  // Chart 3: IoT Shock & Temp Impact
  const ctxIoT = document.getElementById('chartIoT');
  if (ctxIoT) {
    new Chart(ctxIoT, {
      type: 'bar',
      data: {
        labels: ['Bình thường', 'Quá nhiệt (Temp)', 'Va đập (Shock)', 'Cả 2 cảnh báo'],
        datasets: [{
          label: 'Tỷ lệ giao trễ (%)',
          data: [55.34, 54.91, 97.35, 97.68],
          backgroundColor: ['#16a34a', '#f59e0b', '#dc2626', '#991b1b'],
          borderRadius: 6,
          barPercentage: 0.5
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false },
          tooltip: {
            backgroundColor: '#0f172a',
            borderColor: '#dc2626',
            borderWidth: 1,
            callbacks: {
              label: (context) => ` Tỷ lệ trễ: ${context.parsed.y}%`
            }
          }
        },
        scales: {
          y: {
            min: 0,
            max: 110,
            ticks: { color: '#64748b', font: { size: 10 }, callback: v => v + '%' },
            grid: { color: '#e2e8f0' }
          },
          x: {
            ticks: { color: '#0f172a', font: { weight: '600', size: 10 } },
            grid: { display: false }
          }
        }
      }
    });
  }

  // Chart 4: Top Feature Importance
  const ctxFeatures = document.getElementById('chartFeatures');
  if (ctxFeatures) {
    new Chart(ctxFeatures, {
      type: 'doughnut',
      data: {
        labels: ['Hãng 3PL', 'Nghẽn cảng', 'Thị trường', 'Va đập IoT', 'Cơ sở', 'Khác'],
        datasets: [{
          data: [28.22, 18.36, 15.42, 12.80, 9.65, 15.55],
          backgroundColor: ['#034EA2', '#0072de', '#7c3aed', '#dc2626', '#d97706', '#64748b'],
          borderColor: '#ffffff',
          borderWidth: 2
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: {
            position: 'right',
            labels: { color: '#334155', font: { size: 10, weight: '500' }, boxWidth: 12, padding: 8 }
          },
          tooltip: {
            backgroundColor: '#0f172a',
            borderColor: '#034EA2',
            borderWidth: 1,
            callbacks: {
              label: (context) => ` Trọng số: ${context.parsed}%`
            }
          }
        }
      }
    });
  }
}
