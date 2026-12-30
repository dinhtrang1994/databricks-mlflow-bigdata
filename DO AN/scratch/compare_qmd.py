import os

p1 = '04_Tai_Lieu_QMD/Do_An_BigData_Late_Delivery.qmd'
p2 = 'brick/Do_An_BigData_Late_Delivery_Databricks.qmd'

print('p1 exists:', os.path.exists(p1), os.path.getsize(p1) if os.path.exists(p1) else 0)
print('p2 exists:', os.path.exists(p2), os.path.getsize(p2) if os.path.exists(p2) else 0)

