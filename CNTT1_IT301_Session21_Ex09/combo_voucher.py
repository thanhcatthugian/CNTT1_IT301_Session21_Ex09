"""Gợi ý combo hai dịch vụ dùng hết voucher trên iVIVU: vét cạn để đối chiếu, bảng băm để chạy thật."""


def clean_prices(services):
    """Có sẵn. Trả list giá theo đúng thứ tự của services (mỗi phần tử là bộ (tên, giá))."""
    return [price for name, price in services]


def find_combo_brute(prices, voucher):
    """Vét cạn: trả (i, j) đầu tiên với i < j, hai giá đều lớn hơn 0 và tổng bằng voucher; không có thì None."""
    for i in range(len(prices)-1):
        for j in range(i+1,len(prices)):
            total = prices[i]+prices[j]
            if i<j and prices[i] > 0 and prices[j]>0 and total==voucher:
                return (i,j)
    return None


def find_combo_hash(prices, voucher):
    """Duyệt một lượt với từ điển: trả (i, j) với i < j, hai giá đều lớn hơn 0 và tổng bằng voucher; không có thì None."""
    seen = {}
    for i in range(len(prices)):
        if prices[i]<=0:
            continue
        need = voucher - prices[i]
        if need in seen and need > 0:
            return (seen[need],i)
        if prices[i] not in seen:
            seen[prices[i]] = i
    return None


def suggest(services, voucher):
    """Dòng gợi ý cho một voucher: "Voucher 730: Spa + Tour nửa ngày (480 + 250)" hoặc "Voucher 960: chưa có combo phù hợp"."""
    price = clean_prices(services)
    combo = find_combo_hash(price,voucher)
    if not combo:
        return f"Voucher {voucher}: chưa có combo phù hợp"
    i,j = combo
    name1,price1 = services[i]
    name2,price2 = services[j]
    return f"Voucher {voucher}: {name1} + {name2} ({price1} + {price2})"

def suggest_all(services, vouchers):
    """List dòng gợi ý cho từng voucher, thêm một dòng tổng "Có combo: <a>/<b> voucher"."""
    lines = []
    count = 0
    for i in vouchers:
        line = suggest(services,i)
        lines.append(line)
        if "chưa có combo phù hợp" not in line:
            count+=1
    lines.append(f"Có combo: {count}/{len(vouchers)} voucher")
    return lines



if __name__ == "__main__":
    services = [("Đưa đón sân bay", 150), ("Bữa tối", 320), ("Spa", 480), ("Thuê xe máy", 0),
                ("Tour nửa ngày", 250), ("Bữa tối trên du thuyền", 600), ("Massage chân", 410), ("Tour đêm", 250)]
    for line in suggest_all(services, [730, 500, 960, 150, 1080]):
        print(line)
    print(suggest_all([], [500]))
