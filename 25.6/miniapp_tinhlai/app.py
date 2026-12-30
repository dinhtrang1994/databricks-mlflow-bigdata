import math
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from typing import List, Optional

app = FastAPI(title="Bank Interest Calculator API")

# Input Schema
class InterestRequest(BaseModel):
    method: str = Field(..., description="lai_don or lai_kep")
    principal: float = Field(..., gt=0, description="Số tiền gốc ban đầu")
    rate: float = Field(..., ge=0, description="Lãi suất năm (%)")
    duration: float = Field(..., gt=0, description="Kỳ hạn gửi")
    duration_unit: str = Field(..., description="tuan, thang, quy, nam")
    compound_frequency: Optional[int] = Field(12, description="m - Số lần ghép lãi trong năm")

# Response Schedule Row Schema
class ScheduleRow(BaseModel):
    period: int
    start_balance: float
    interest_earned: float
    end_balance: float
    accumulated_interest: float

# Response Schema
class InterestResponse(BaseModel):
    principal: float
    interest: float
    total: float
    formula: str
    formula_desc: str
    schedule: List[ScheduleRow]

@app.post("/api/calculate", response_model=InterestResponse)
def calculate_interest(req: InterestRequest):
    r = req.rate / 100.0
    P = req.principal
    unit = req.duration_unit.lower()
    
    if unit == "nam":
        t = req.duration
        num_periods = int(req.duration)
        period_label = "Năm"
    elif unit == "quy":
        t = req.duration / 4.0
        num_periods = int(req.duration)
        period_label = "Quý"
    elif unit == "thang":
        t = req.duration / 12.0
        num_periods = int(req.duration)
        period_label = "Tháng"
    elif unit == "tuan":
        t = req.duration / 52.0
        num_periods = int(req.duration)
        period_label = "Tuần"
    else:
        raise HTTPException(status_code=400, detail="Đơn vị kỳ hạn không hợp lệ.")
        
    schedule = []
    
    if req.method == "lai_don":
        total = P * (1 + r * t)
        interest = total - P
        formula = "A = P(1 + rt)"
        formula_desc = f"Lãi đơn: Tiền lãi phát sinh tuyến tính theo thời gian. Lãi suất {req.rate}% / năm trong {req.duration} {period_label}."
        
        current_balance = P
        for k in range(1, num_periods + 1):
            if num_periods <= 0:
                break
            if unit == "nam":
                t_k = k
            elif unit == "quy":
                t_k = k / 4.0
            elif unit == "thang":
                t_k = k / 12.0
            elif unit == "tuan":
                t_k = k / 52.0
            
            end_val = P * (1 + r * t_k)
            int_earned = end_val - current_balance
            accum_int = end_val - P
            
            schedule.append(ScheduleRow(
                period=k,
                start_balance=round(current_balance, 2),
                interest_earned=round(int_earned, 2),
                end_balance=round(end_val, 2),
                accumulated_interest=round(accum_int, 2)
            ))
            current_balance = end_val
            
    elif req.method == "lai_kep":
        m = req.compound_frequency
        if not m or m <= 0:
            m = 12
            
        total = P * math.pow((1 + r / m), m * t)
        interest = total - P
        
        compounding_desc = {
            365: "Hằng ngày",
            52: "Hằng tuần",
            12: "Hằng tháng",
            4: "Hằng quý",
            2: "Nửa năm",
            1: "Hằng năm"
        }
        freq_label = compounding_desc.get(m, f"Ghép lãi {m} lần/năm")
        formula = "A = P(1 + r/m)^(mt)"
        formula_desc = f"Lãi kép: Kỳ hạn ghép lãi: {freq_label} ($m = {m}$). Lãi suất {req.rate}% / năm trong {req.duration} {period_label}."
        
        current_balance = P
        for k in range(1, num_periods + 1):
            if num_periods <= 0:
                break
            if unit == "nam":
                t_k = k
            elif unit == "quy":
                t_k = k / 4.0
            elif unit == "thang":
                t_k = k / 12.0
            elif unit == "tuan":
                t_k = k / 52.0
                
            end_val = P * math.pow((1 + r / m), m * t_k)
            int_earned = end_val - current_balance
            accum_int = end_val - P
            
            schedule.append(ScheduleRow(
                period=k,
                start_balance=round(current_balance, 2),
                interest_earned=round(int_earned, 2),
                end_balance=round(end_val, 2),
                accumulated_interest=round(accum_int, 2)
            ))
            current_balance = end_val
    else:
        raise HTTPException(status_code=400, detail="Phương pháp tính lãi không hợp lệ.")
        
    return InterestResponse(
        principal=round(P, 2),
        interest=round(interest, 2),
        total=round(total, 2),
        formula=formula,
        formula_desc=formula_desc,
        schedule=schedule
    )

# Mount static files folder
app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
