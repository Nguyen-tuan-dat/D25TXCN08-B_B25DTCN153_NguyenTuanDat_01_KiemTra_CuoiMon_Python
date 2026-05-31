import json
import os

DATA_FILE = "data.json"
danh_sach_cau_thu = []

MENU = """
    ============================================
        QUẢN LÝ CẦU THỦ BÓNG ĐÁ - MENU CHÍNH
    ============================================
    1. Hiển thị danh sách cầu thủ
    2. Thêm mới cầu thủ
    3. Cập nhật thông tin cầu thủ
    4. Xóa cầu thủ
    5. Tìm kiếm cầu thủ
    6. Sắp xếp danh sách cầu thủ
    7. Thống kê số lượng cầu thủ theo danh hiệu
    8. Liệt kê cầu thủ theo danh hiệu
    9. Hiển thị danh hiệu cao nhất / thấp nhất
    10. Thoát
    ============================================
"""
print("Chào mừng đến với chương trình Quản lý Cầu thủ Bóng đá!")
print()

if os.path.exists(DATA_FILE):
    f = open(DATA_FILE, "r", encoding="utf-8")
    danh_sach_cau_thu = json.load(f)
    f.close()
    print(f"Đã tải {len(danh_sach_cau_thu)} cầu thủ từ '{DATA_FILE}'.")
else:
    print(f"Không tìm thấy file '{DATA_FILE}'. Bắt đầu với danh sách rỗng.")
input("\nNhan Enter de tiep tuc...")

while True:
    print(MENU)
    lua_chon = input("Nhập lựa chọn của bạn: ").strip()
    match lua_chon:
        case "1":
            print("\n===== DANH SÁCH CẦU THỦ =====")

            if os.path.exists(DATA_FILE):
                try:
                    with open(DATA_FILE, "r", encoding="utf-8") as f:
                        danh_sach_cau_thu = json.load(f)
                    print(f"Đã tải {len(danh_sach_cau_thu)} cầu thủ từ '{DATA_FILE}'.")
                except:
                    danh_sach_cau_thu = []
                    print("File dữ liệu bị lỗi hoặc rỗng.")

            if len(danh_sach_cau_thu) == 0:
                print("Danh sách trống.")
            else:
                print()
                print(f"{'STT':<5} {'Ma CT':<8} {'Tên cầu thủ':<20} {'Số trận':<9} {'Bàn thắng':<11} {'Kiến tạo':<10} {'Diem':<7} {'Danh hieu'}")
                print("  " + "-" * 85)
                for i in range(len(danh_sach_cau_thu)):
                    ct = danh_sach_cau_thu[i]
                    print(f"{i+1:<5} {ct['ma_ct']:<8} {ct['ten_ct']:<20} {ct['so_tran']:<9} {ct['ban_thang']:<11} {ct['kien_tao']:<10} {ct['diem_thanh_tich']:<7} {ct['danh_hieu']}")
                print("  " + "-" * 85)
        case "2":
            print("\n===== THÊM MỚI CẦU THỦ =====")
            ma_hop_le = False
            while not ma_hop_le:
                ma = input("Ma cau thu: ").strip().upper()
                if ma == "":
                    print("Mã không dược để trống. Nhập lại.")
                else:
                    da_ton_tai = False
                    for ct in danh_sach_cau_thu:
                        if ct["ma_ct"].upper() == ma:
                            da_ton_tai = True
                    if da_ton_tai:
                        print(f"Ma '{ma}' đã tồn tại. Vui lòng nhập mã khác.")
                    else:
                        ma_hop_le = True

            ten = ""
            while ten == "":
                ten = input("Tên cầu thủ: ").strip()
                if ten == "":
                    print("Tên không dược để trống. Nhập lại.")

            so_tran_hop_le = False
            while not so_tran_hop_le:
                so_tran_str = input("So tran: ").strip()
                if so_tran_str.isdigit():
                    so_tran = int(so_tran_str)
                    so_tran_hop_le = True
                else:
                    print("Vui lòng nhập số nguyên >= 0.")

            ban_thang_hop_le = False
            while not ban_thang_hop_le:
                ban_thang_str = input("Ban thang: ").strip()
                if ban_thang_str.isdigit():
                    ban_thang = int(ban_thang_str)
                    ban_thang_hop_le = True
                else:
                    print("Vui lòng nhập số nguyên >= 0.")

            kien_tao_hop_le = False
            while not kien_tao_hop_le:
                kien_tao_str = input("Kien tao: ").strip()
                if kien_tao_str.isdigit():
                    kien_tao = int(kien_tao_str)
                    kien_tao_hop_le = True
                else:
                    print("Vui lòng nhập số nguyên >= 0.")

            diem = ban_thang * 2 + kien_tao
            if diem > 40:
                danh_hieu = "Vàng"
            elif diem > 20:
                danh_hieu = "Bạc"
            else:
                danh_hieu = "Đồng"

            cau_thu_moi = {
                "ma_ct": ma,
                "ten_ct": ten,
                "so_tran": so_tran,
                "ban_thang": ban_thang,
                "kien_tao": kien_tao,
                "diem_thanh_tich": diem,
                "danh_hieu": danh_hieu
            }
            danh_sach_cau_thu.append(cau_thu_moi)

            f = open(DATA_FILE, "w", encoding="utf-8")
            json.dump(danh_sach_cau_thu, f, ensure_ascii=False, indent=2)
            f.close()
            print(f"\nDa them cau thu '{ten}' | Diem: {diem} | Danh hieu: {danh_hieu}")

        case "3":
            print("\n===== CẬP NHẬT THÔNG TIN CẦU THỦ =====")
            ma = input("Nhập mã cầu thủ cần cập nhật: ").strip().upper()

            vi_tri = -1
            for i in range(len(danh_sach_cau_thu)):
                if danh_sach_cau_thu[i]["ma_ct"].upper() == ma:
                    vi_tri = i

            if vi_tri == -1:
                print(f"Không tìm thấy cầu thủ có mã '{ma}'.")
            else:
                ct = danh_sach_cau_thu[vi_tri]
                print(f"\nCầu thủ: {ct['ten_ct']} | Bàn thắng: {ct['ban_thang']} | Kiến tạo: {ct['kien_tao']} | Điểm: {ct['diem_thanh_tich']} | Danh hiệu: {ct['danh_hieu']}")

                ban_thang_hop_le = False
                while not ban_thang_hop_le:
                    ban_thang_str = input("Bàn thắng mới: ").strip()
                    if ban_thang_str.isdigit():
                        ban_thang = int(ban_thang_str)
                        ban_thang_hop_le = True
                    else:
                        print("Vui lòng nhập số nguyên >= 0.")

                kien_tao_hop_le = False
                while not kien_tao_hop_le:
                    kien_tao_str = input("Kiến tạo mới: ").strip()
                    if kien_tao_str.isdigit():
                        kien_tao = int(kien_tao_str)
                        kien_tao_hop_le = True
                    else:
                        print("Vui lòng nhập số nguyên >= 0.")

                diem = ban_thang * 2 + kien_tao
                if diem > 40:
                    danh_hieu = "Vàng"
                elif diem > 20:
                    danh_hieu = "Bạc"
                else:
                    danh_hieu = "Đồng"

                danh_sach_cau_thu[vi_tri]["ban_thang"] = ban_thang
                danh_sach_cau_thu[vi_tri]["kien_tao"] = kien_tao
                danh_sach_cau_thu[vi_tri]["diem_thanh_tich"] = diem
                danh_sach_cau_thu[vi_tri]["danh_hieu"] = danh_hieu

                f = open(DATA_FILE, "w", encoding="utf-8")
                json.dump(danh_sach_cau_thu, f, ensure_ascii=False, indent=2)
                f.close()

                print(f"Cập nhật thành công! Điểm mới: {diem} | Danh hiệu mới: {danh_hieu}")
        case "4":
            print("\n===== XÓA CẦU THỦ =====")
            ma = input("Nhap ma cau thu can xoa: ").strip().upper()

            vi_tri = -1
            for i in range(len(danh_sach_cau_thu)):
                if danh_sach_cau_thu[i]["ma_ct"].upper() == ma:
                    vi_tri = i

            if vi_tri == -1:
                print(f"Khong tim thấy cau thủ có mã '{ma}'.")
            else:
                ct = danh_sach_cau_thu[vi_tri]
                print(f"\nCau thu: {ct['ten_ct']} ({ct['ma_ct']})")
                xac_nhan = input("Ban co chac muon xoa? (y/n): ").strip().lower()
                if xac_nhan == "y":
                    danh_sach_cau_thu.pop(vi_tri)
                    f = open(DATA_FILE, "w", encoding="utf-8")
                    json.dump(danh_sach_cau_thu, f, ensure_ascii=False, indent=2)
                    f.close()
                    print(f"Đã xóa cau thu '{ct['ten_ct']}'.")
                else:
                    print("Hủy xóa.")
        case "5":
            print("\n===== TÌM KIẾM CẦU THỦ =====")
            print("  1. Tìm theo Mã")
            print("  2. Tìm theo Tên (gần đúng)")
            cach_tim = input("Chọn cách tìm kiếm (1/2): ").strip()

            ket_qua = []
            if cach_tim == "1":
                ma = input("Nhap ma cau thu: ").strip().upper()
                for ct in danh_sach_cau_thu:
                    if ct["ma_ct"].upper() == ma:
                        ket_qua.append(ct)
            elif cach_tim == "2":
                tu_khoa = input("Nhap ten (gan dung): ").strip().lower()
                for ct in danh_sach_cau_thu:
                    if tu_khoa in ct["ten_ct"].lower():
                        ket_qua.append(ct)
            else:
                print("Lua chon khong hop le.")
            if len(ket_qua) > 0:
                print(f"\nTim thay {len(ket_qua)} ket qua:")
                print()
                print(f"  {'STT':<5} {'Ma CT':<8} {'Ten cau thu':<20} {'So tran':<9} {'Ban thang':<11} {'Kien tao':<10} {'Diem':<7} {'Danh hieu'}")
                print("  " + "-" * 85)
                for i in range(len(ket_qua)):
                    ct = ket_qua[i]
                    print(f"  {i+1:<5} {ct['ma_ct']:<8} {ct['ten_ct']:<20} {ct['so_tran']:<9} {ct['ban_thang']:<11} {ct['kien_tao']:<10} {ct['diem_thanh_tich']:<7} {ct['danh_hieu']}")
                print("  " + "-" * 85)
            elif cach_tim in ["1", "2"]:
                print("Khong tim thay cau thu phu hop.")
        case "6":
            print("\n===== SAP XEP DANH SACH =====")
            print("  1. Sap xep theo Diem thanh tich (giam dan)")
            print("  2. Sap xep theo Ban thang (giam dan)")
            tieu_chi = input("Chon tieu chi sap xep (1/2): ").strip()

            if tieu_chi == "1":
                danh_sach_cau_thu.sort(key=lambda ct: ct["diem_thanh_tich"], reverse=True)
                print("\nDa sap xep theo Diem thanh tich giam dan:")
            elif tieu_chi == "2":
                danh_sach_cau_thu.sort(key=lambda ct: ct["ban_thang"], reverse=True)
                print("\nDa sap xep theo Ban thang giam dan:")
            else:
                print("Lua chon khong hop le.")
                tieu_chi = ""
            if tieu_chi in ["1", "2"]:
                print()
                print(f"  {'STT':<5} {'Ma CT':<8} {'Ten cau thu':<20} {'So tran':<9} {'Ban thang':<11} {'Kien tao':<10} {'Diem':<7} {'Danh hieu'}")
                print("  " + "-" * 85)
                for i in range(len(danh_sach_cau_thu)):
                    ct = danh_sach_cau_thu[i]
                    print(f"  {i+1:<5} {ct['ma_ct']:<8} {ct['ten_ct']:<20} {ct['so_tran']:<9} {ct['ban_thang']:<11} {ct['kien_tao']:<10} {ct['diem_thanh_tich']:<7} {ct['danh_hieu']}")
                print("  " + "-" * 85)

                f = open(DATA_FILE, "w", encoding="utf-8")
                json.dump(danh_sach_cau_thu, f, ensure_ascii=False, indent=2)
                f.close()
        case "7":
            print("\n===== THONG KE DANH HIEU =====")
            so_vang = 0
            so_bac = 0
            so_dong = 0
            for ct in danh_sach_cau_thu:
                if ct["danh_hieu"] == "Vàng":
                    so_vang += 1
                elif ct["danh_hieu"] == "Bạc":
                    so_bac += 1
                elif ct["danh_hieu"] == "Đồng":
                    so_dong += 1
            print()
            print(f"  {'Danh hieu':<15} {'So luong'}")
            print("  " + "-" * 30)
            print(f"  {'Vàng':<15} {so_vang}")
            print(f"  {'Bạc':<15} {so_bac}")
            print(f"  {'Đồng':<15} {so_dong}")
            print("  " + "-" * 30)
            print(f"  {'Tổng cộng':<15} {so_vang + so_bac + so_dong}")
            print()
        case "8":
            print("\n===== THONG KE SO LUONG THEO DANH HIEU =====")
            nhom_vang = []
            nhom_bac = []
            nhom_dong = []
            for ct in danh_sach_cau_thu:
                if ct["danh_hieu"] == "Vàng":
                    nhom_vang.append(ct)
                elif ct["danh_hieu"] == "Bạc":
                    nhom_bac.append(ct)
                elif ct["danh_hieu"] == "Đồng":
                    nhom_dong.append(ct)
            print(f"\nDanh hieu Vang ({len(nhom_vang)} cau thu):")
            if len(nhom_vang) == 0:
                print("  (Khong co)")
            else:
                for ct in nhom_vang:
                    print(f"  - [{ct['ma_ct']}] {ct['ten_ct']} | Diem: {ct['diem_thanh_tich']}")
            print(f"\nDanh hieu Bạc ({len(nhom_bac)} cau thu):")
            if len(nhom_bac) == 0:
                print("  (Khong co)")
            else:
                for ct in nhom_bac:
                    print(f"  - [{ct['ma_ct']}] {ct['ten_ct']} | Diem: {ct['diem_thanh_tich']}")
            print(f"\nDanh hiệu Đồng ({len(nhom_dong)} cau thu):")
            if len(nhom_dong) == 0:
                print("  (Không có)")
            else:
                for ct in nhom_dong:
                    print(f"  - [{ct['ma_ct']}] {ct['ten_ct']} | Diem: {ct['diem_thanh_tich']}")
        case "9":
            print("\n===== DANH HIỆU CAO NHẤT / THẤP NHẤT =====")

            if len(danh_sach_cau_thu) == 0:
                print("Danh sách trống.")
            else:
                thu_tu = {"Vàng": 3, "Bạc": 2, "Đồng": 1}

                muc_cao_nhat = thu_tu.get(danh_sach_cau_thu[0]["danh_hieu"], 0)
                muc_thap_nhat = thu_tu.get(danh_sach_cau_thu[0]["danh_hieu"], 0)
                for ct in danh_sach_cau_thu:
                    muc = thu_tu.get(ct["danh_hieu"], 0)
                    if muc > muc_cao_nhat:
                        muc_cao_nhat = muc
                    if muc < muc_thap_nhat:
                        muc_thap_nhat = muc

                ten_cao = ""
                ten_thap = ""
                for dh, muc in thu_tu.items():
                    if muc == muc_cao_nhat:
                        ten_cao = dh
                    if muc == muc_thap_nhat:
                        ten_thap = dh

                nhom_cao = []
                nhom_thap = []
                for ct in danh_sach_cau_thu:
                    if ct["danh_hieu"] == ten_cao:
                        nhom_cao.append(ct)
                    if ct["danh_hieu"] == ten_thap:
                        nhom_thap.append(ct)

                print(f"\nDanh hiệu cao nhất: {ten_cao} ({len(nhom_cao)} cau thu)")
                print()
                print(f"  {'STT':<5} {'Ma CT':<8} {'Ten cau thu':<20} {'So tran':<9} {'Ban thang':<11} {'Kien tao':<10} {'Diem':<7} {'Danh hieu'}")
                print("  " + "-" * 85)
                for i in range(len(nhom_cao)):
                    ct = nhom_cao[i]
                    print(f"  {i+1:<5} {ct['ma_ct']:<8} {ct['ten_ct']:<20} {ct['so_tran']:<9} {ct['ban_thang']:<11} {ct['kien_tao']:<10} {ct['diem_thanh_tich']:<7} {ct['danh_hieu']}")
                print("  " + "-" * 85)

                if ten_cao != ten_thap:
                    print(f"\nDanh hiệu thấp nhất: {ten_thap} ({len(nhom_thap)} cau thu)")
                    print()
                    print(f"  {'STT':<5} {'Ma CT':<8} {'Ten cau thu':<20} {'So tran':<9} {'Ban thang':<11} {'Kien tao':<10} {'Diem':<7} {'Danh hieu'}")
                    print("  " + "-" * 85)
                    for i in range(len(nhom_thap)):
                        ct = nhom_thap[i]
                        print(f"  {i+1:<5} {ct['ma_ct']:<8} {ct['ten_ct']:<20} {ct['so_tran']:<9} {ct['ban_thang']:<11} {ct['kien_tao']:<10} {ct['diem_thanh_tich']:<7} {ct['danh_hieu']}")
                    print("  " + "-" * 85)
                else:
                    print("(Tất cả cầu thu có cùng danh hiệu)")
        case "10":
            print("\nCảm ơn dã sử dụng chương trình. Tạm biệt!")
            break
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 10.")
            input("\nNhấn Enter để tiếp tục...")
