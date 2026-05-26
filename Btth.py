branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]  # (Đơn vị: VNĐ)
target_achieved = [True, True, False, True, False]  # True là Đạt chỉ tiêu

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")
    choose = input("Nhập lựa chọn của bạn (1-4): ")

    match choose:
        case "1":
            print("\n--- BÁO CÁO DOANH THU TỔNG HỢP ---")
            print(f"{'Tên Cơ Sở':<30} | {'Doanh Thu':<15} | {'Trạng Thái'}")
            print("-" * 65)

            for i in range(len(branch_names)):
                status = "Đạt" if target_achieved[i] else "Không Đạt"
                print(f"{branch_names[i]:<30} | {daily_revenues[i]:<15} | {status}")
            print("-" * 65)
            total = sum(daily_revenues)
            print(f"=> TỔNG DOANH THU TOÀN VÙNG: {total} VNĐ\n")

        case "2":
            max = daily_revenues[0]
            min = daily_revenues[0]
            max_index = 0
            min_index = 0
            for index, value in enumerate(daily_revenues):
                if max < value:
                    max = value
                    max_index = index
                elif min > value:
                    min = value
                    min_index = index
            print(f"Chi nhánh có doanh thu cao nhất là: {branch_names[max_index]} với doanh thu là: {max} VND")
            print(f"Chi nhánh có doanh thu thấp nhất là: {branch_names[min_index]} với doanh thu là: {min} VND")

        case "3":
            failed_branches = []
            for i in range(len(branch_names)):
                if target_achieved[i] == False:
                    failed_branches.append(branch_names[i])

            print("--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---")
            print(failed_branches)

        case "4":
            print("Đã thoát chương trình!")
            break
        case _:
            print("[Loi] Lua chon khong hop le, vui long nhap lai so tu 1 den 4!!")