import threading
import time

def cong_viec_doc_lap_that_su():
    print("\n===== Công việc ĐỘC LẬP THẬT SỰ - an toàn khi song song =====")
    ket_qua = {}
    def tinh_binh_phuong(so, dict_ket_qua):
        print(f"  Bắt đầu tính bình phương của {so}")
        time.sleep(0.5)
        dict_ket_qua[so] = so * so
    danh_sach_so = [2, 5, 9, 12]
    threads = [threading.Thread(target=tinh_binh_phuong, args=(so, ket_qua)) for so in danh_sach_so]
    for t in threads: t.start()
    for t in threads: t.join()
    print("Kết quả:", ket_qua)
    print("=> Kết quả LUÔN ĐÚNG vì mỗi thread chỉ đụng vào phần dữ liệu RIÊNG của nó.")

def tuong_doc_lap_nhung_dung_chung():
    print("\n===== Nhìn tưởng độc lập, nhưng thực ra ĐỤNG CHUNG tài nguyên =====")
    tong_diem = 0
    def cham_diem(ten_hoc_sinh, diem):
        nonlocal tong_diem
        print(f"  Đang chấm điểm cho {ten_hoc_sinh}...")
        time.sleep(0.3)
        for _ in range(2000):
            gia_tri_doc = tong_diem      
            time.sleep(0)                 
            tong_diem = gia_tri_doc + diem
    hoc_sinh = [("An", 1), ("Binh", 1), ("Chi", 1)]
    mong_doi = sum(d for _, d in hoc_sinh) * 2000
    threads = [threading.Thread(target=cham_diem, args=(ten, diem)) for ten, diem in hoc_sinh]
    for t in threads: t.start()
    for t in threads: t.join()
    print(f"Tổng điểm (mong đợi = {mong_doi}): {tong_diem}  (lệch {mong_doi - tong_diem})")
    print("=> Việc chấm điểm từng học sinh là độc lập, nhưng vì CỘNG DỒN vào 1 biến chung")
    print("   nên vẫn có thể ra kết quả SAI nếu không dùng Lock - điểm dễ nhầm lẫn nhất.")

def khac_phuc_bang_lock():
    print("\n===== Vẫn 3 việc độc lập, thêm Lock vì có cộng dồn chung =====")
    tong_diem = 0
    khoa = threading.Lock()
    def cham_diem(ten_hoc_sinh, diem, khoa):
        nonlocal tong_diem
        print(f"  Đang chấm điểm cho {ten_hoc_sinh}...")
        time.sleep(0.3)
        for _ in range(2000):
            with khoa:
                gia_tri_doc = tong_diem
                time.sleep(0)
                tong_diem = gia_tri_doc + diem
    hoc_sinh = [("An", 1), ("Binh", 1), ("Chi", 1)]
    mong_doi = sum(d for _, d in hoc_sinh) * 2000
    threads = [threading.Thread(target=cham_diem, args=(ten, diem, khoa)) for ten, diem in hoc_sinh]
    for t in threads: t.start()
    for t in threads: t.join()
    print(f"Tổng điểm (mong đợi = {mong_doi}): {tong_diem}  (lệch {mong_doi - tong_diem})")
    print("=> Vẫn giữ lợi ích chạy song song, chỉ khóa đúng đoạn đụng dữ liệu chung -> LUÔN đúng.")

def scheduler_xu_ly_nhieu_viec():
    print("\n===== Tổng thời gian ≈ thời gian việc LÂU NHẤT =====")
    def cong_viec(ten, thoi_gian):
        print(f"  Bắt đầu: {ten} (mất {thoi_gian}s)")
        time.sleep(thoi_gian)
        print(f"  Xong: {ten}")
    danh_sach_viec = [("Tải ảnh A", 1), ("Tải ảnh B", 3), ("Tải ảnh C", 2), ("Tải ảnh D", 1.5)]
    start = time.time()
    threads = [threading.Thread(target=cong_viec, args=(ten, tg)) for ten, tg in danh_sach_viec]
    for t in threads: t.start()
    for t in threads: t.join()
    thoi_gian_thuc_te = time.time() - start
    tong_neu_tuan_tu = sum(tg for _, tg in danh_sach_viec)
    print(f"\nNếu chạy tuần tự sẽ mất: {tong_neu_tuan_tu}s")
    print(f"Chạy song song thực tế mất: {thoi_gian_thuc_te:.1f}s")
    print("=> Thời gian song song xấp xỉ THỜI GIAN CỦA VIỆC LÂU NHẤT (Tải ảnh B = 3s).")


def gioi_han_so_thread_dong_thoi():
    print("\n===== Giới hạn số việc chạy đồng thời bằng Semaphore =====")
    gioi_han = threading.Semaphore(2) 
    def tai_du_lieu(ten):
        with gioi_han:
            print(f"  [{ten}] bắt đầu tải (đang chiếm 1 trong 2 suất)")
            time.sleep(1)
            print(f"  [{ten}] tải xong, nhường suất cho việc khác")
    danh_sach = [f"File-{i}" for i in range(1, 6)]
    threads = [threading.Thread(target=tai_du_lieu, args=(ten,)) for ten in danh_sach]
    start = time.time()
    for t in threads: t.start()
    for t in threads: t.join()
    print(f"\nTổng thời gian: {time.time() - start:.1f}s")
    print("=> 5 việc độc lập, nhưng chỉ 2 việc chạy CÙNG LÚC tại 1 thời điểm.")

if __name__ == "__main__":
    cong_viec_doc_lap_that_su()
    tuong_doc_lap_nhung_dung_chung()
    khac_phuc_bang_lock()
    scheduler_xu_ly_nhieu_viec()
    gioi_han_so_thread_dong_thoi()
