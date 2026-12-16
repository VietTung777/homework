
order_id      = 'ORD-01'
is_active_raw = ' false '   
status_raw    = ' paid '
price_raw     = ' 1,250,000 VND '
qty           = 2
disc          = 0.15

is_active = is_active_raw.strip().lower() == 'true'
status = status_raw.strip().upper()

if not is_active:
    print("LOAI - sản phẩm ngừng hoạt động")
elif status != 'PAID':
    print("LOAI - đơn hàng chưa thanh toán")
elif qty <= 0:
    print("LOAI - số lượng phải lớn hơn 0")
elif not (0 <= disc <= 1):
    print("LOAI - mức giảm giá không hợp lệ")
else:
    price_clean = price_raw.upper().replace('VND', '').replace(',', '').strip()
    price = int(price_clean)

    doanh_thu = round(qty * price * (1 - disc))
    print(f"HOP LE - {doanh_thu:,} VND")




    if (wages > 50 )
        print("luong cao")
    else(wages > 20 ; wages < 50 )
        print("luong trung binh")
    else(wages < 20) 
        print("luong thap")
    
