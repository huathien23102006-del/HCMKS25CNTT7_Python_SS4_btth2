in_day = int(input("Nhập số ngày: "))
total_revenue = 0
count_day = 0
total_day = 0
for i in range(1, in_day + 1):
    in_revenue = int(input(f"Nhập doanh thu ngày {i}: "))
    total_revenue = total_revenue + in_revenue

    total_day += 1

    if (in_revenue >= 5000000):
        count_day += 1

ave_rev = total_revenue / total_day

print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print("Tổng doanh thu cả tuần: ",total_revenue," VND")
print("Doanh thu trung bình mỗi ngày: ",ave_rev, " VND")
print("Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): ", count_day)