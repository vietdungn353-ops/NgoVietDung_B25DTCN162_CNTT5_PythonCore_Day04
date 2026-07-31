def safe_process_invoice(order_id, raw_total, discount_code, is_vip):
    try:
        subtotal = float(raw_total)

        discount_rate = 0

        if is_vip and discount_code == "VIP10":
            discount_rate = 0.1
        elif is_vip and discount_code == "VIP20":
            discount_rate = 0.2

        subtotal = subtotal * (1 - discount_rate)
        vat = subtotal * 0.1
        final_total = subtotal + vat

        if final_total >= 10000000:
            tier = "HÓA ĐƠN LỚN (VIP)"
        else:
            tier = "HÓA ĐƠN THƯỜNG"

        return final_total, tier

    except ValueError:
        print(
            f"⚠️ Xử lý lỗi [{order_id}]: Số tiền '{raw_total}' không hợp lệ! Bỏ qua đơn hàng.")
        return None, "LỖI"


orders = [
    {"id": "DH01", "total": "12500000", "discount_code": "VIP10", "is_vip": True},
    {"id": "DH02", "total": "450000", "discount_code": "INVALID", "is_vip": False},
    {"id": "DH03", "total": "ABC_ERROR", "discount_code": "", "is_vip": False}
]

print("=== BÁO CÁO THỰC THI HÓA ĐƠN ===")

for order in orders:
    total, tier = safe_process_invoice(
        order["id"],
        order["total"],
        order["discount_code"],
        order["is_vip"]
    )

    if total:
        print(f"[{order['id']}] Tổng thanh toán: {total:,.0f} VNĐ [{tier}]")
