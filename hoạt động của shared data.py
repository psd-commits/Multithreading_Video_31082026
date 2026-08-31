import threading
import time
import queue

def co_che_doc_sua_ghi():
    print("\n===== Cơ chế Đọc - Sửa - Ghi bên trong 1 lệnh cộng =====")
    tong = 0
    def cong_them(ten, so_lan):
        nonlocal tong
        for i in range(so_lan):
            gia_tri_doc = tong
            time.sleep(0)
            gia_tri_moi = gia_tri_doc + 1
            tong = gia_tri_moi
    t1 = threading.Thread(target=cong_them, args=("Thread-A", 3000))
    t2 = threading.Thread(target=cong_them, args=("Thread-B", 3000))
    t1.start(); t2.start()
    t1.join(); t2.join()
    print(f"Kết quả: {tong} (mong đợi = 6000)")
    print("=> Nếu Thread-B 'chen' vào ĐÚNG LÚC Thread-A vừa đọc xong nhưng chưa kịp ghi,")
    print("   thì 1 lần cộng của A sẽ bị 'mất'.")

def xem_ro_interleaving():
    print("\n===== Quan sát các bước ĐỌC/GHI xen kẽ giữa các thread =====")
    tong = 0
    lock_in = threading.Lock()
    def cong_them(ten, so_lan):
        nonlocal tong
        for i in range(so_lan):
            gia_tri_doc = tong
            with lock_in:
                print(f"  [{ten}] ĐỌC được tong = {gia_tri_doc}")
            time.sleep(0.05)
            tong = gia_tri_doc + 1
            with lock_in:
                print(f"  [{ten}] GHI tong = {gia_tri_doc + 1}")
    t1 = threading.Thread(target=cong_them, args=("Thread-A", 3))
    t2 = threading.Thread(target=cong_them, args=("Thread-B", 3))
    t1.start(); t2.start()
    t1.join(); t2.join()
    print(f"\nKết quả cuối: {tong} (mong đợi = 6)")
    print("=> Các dòng ĐỌC/GHI của Thread-A và Thread-B XEN KẼ nhau - đây là INTERLEAVING,")
    print("   nguyên nhân gốc rễ gây ra race condition.")

def lock_bien_thanh_khoi_khong_chia_cat():
    print("\n===== Lock biến Đọc-Sửa-Ghi thành 1 khối KHÔNG chen ngang =====")
    tong = 0
    khoa = threading.Lock()
    lock_in = threading.Lock()
    def cong_them(ten, so_lan):
        nonlocal tong
        for i in range(so_lan):
            with khoa:
                gia_tri_doc = tong
                with lock_in:
                    print(f"  [{ten}] (đang giữ khóa) ĐỌC tong = {gia_tri_doc}")
                time.sleep(0.05)
                tong = gia_tri_doc + 1
                with lock_in:
                    print(f"  [{ten}] (đang giữ khóa) GHI tong = {gia_tri_doc + 1}")
    t1 = threading.Thread(target=cong_them, args=("Thread-A", 3))
    t2 = threading.Thread(target=cong_them, args=("Thread-B", 3))
    t1.start(); t2.start()
    t1.join(); t2.join()
    print(f"\nKết quả cuối: {tong} (mong đợi = 6)")
    print("=> Log KHÔNG còn xen kẽ: 1 thread phải ĐỌC-GHI XONG TRỌN VẸN")
    print("   rồi mới tới lượt thread kia - đây là cách Lock hoạt động.")

def semaphore_gioi_han_nhieu_thread():
    print("\n===== Semaphore - Shared Data cho phép N thread cùng dùng =====")
    so_ket_noi_toi_da = threading.Semaphore(2)
    def dung_ket_noi_chung(ten):
        print(f"  [{ten}] đang xin 1 suất kết nối...")
        with so_ket_noi_toi_da:
            print(f"  [{ten}] đã CHIẾM được 1 suất, đang dùng kết nối chung")
            time.sleep(1)
            print(f"  [{ten}] dùng xong, TRẢ LẠI suất kết nối")
    threads = [threading.Thread(target=dung_ket_noi_chung, args=(f"Thread-{i}",)) for i in range(1, 5)]
    for t in threads: t.start()
    for t in threads: t.join()
    print("\n=> Semaphore cho phép NHIỀU thread cùng lúc dùng Shared Data,")
    print("   miễn không vượt quá giới hạn đã đặt ra (khác Lock - chỉ đúng 1 thread).")

def queue_shared_data_an_toan_san():
    print("\n===== Queue - cấu trúc Shared Data đã an toàn sẵn =====")
    hang_doi = queue.Queue()
    def san_xuat(ten, so_luong):
        for i in range(so_luong):
            san_pham = f"{ten}-item{i}"
            hang_doi.put(san_pham)
            print(f"  [{ten}] đã đưa vào hàng đợi: {san_pham}")
            time.sleep(0.1)
    producers = [threading.Thread(target=san_xuat, args=(f"Producer-{i}", 3)) for i in range(1, 3)]
    for p in producers: p.start()
    for p in producers: p.join()
    print(f"\nTổng số item trong hàng đợi: {hang_doi.qsize()} (mong đợi = 6)")
    print("=> Queue là cấu trúc THREAD-SAFE có sẵn - nhiều thread cùng .put()/.get()")
    print("   mà KHÔNG CẦN tự viết Lock, vì bên trong Queue đã tự bảo vệ sẵn.")

if __name__ == "__main__":
    co_che_doc_sua_ghi()
    xem_ro_interleaving()
    lock_bien_thanh_khoi_khong_chia_cat()
    semaphore_gioi_han_nhieu_thread()
    queue_shared_data_an_toan_san()
