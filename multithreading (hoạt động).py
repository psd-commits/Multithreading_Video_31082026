import threading
import time

def chay_xen_ke():
    print("\n===== Scheduler luân phiên cấp CPU cho từng thread =====")
    def task(name):
        for i in range(5):
            print(f"[{name}] đang chạy bước {i}")
            time.sleep(0.3)
    t1 = threading.Thread(target=task, args=("Thread-1",))
    t2 = threading.Thread(target=task, args=("Thread-2",))
    t3 = threading.Thread(target=task, args=("Thread-3",))
    t1.start(); t2.start(); t3.start()
    t1.join(); t2.join(); t3.join()
    print("\n=> 3 thread được Scheduler chia nhỏ thời gian, luân phiên chạy xen kẽ.")

def context_switching_qua_thoi_gian():
    print("\n===== Ảnh hưởng của Context Switching (việc CPU-bound) =====")
    def dem_so(gioi_han):
        dem = 0
        while dem < gioi_han:
            dem += 1
    GIOI_HAN = 20_000_000
    start = time.time()
    dem_so(GIOI_HAN)
    dem_so(GIOI_HAN)
    print(f"Chạy tuần tự (không dùng thread): {time.time() - start:.2f}s")
    start = time.time()
    t1 = threading.Thread(target=dem_so, args=(GIOI_HAN,))
    t2 = threading.Thread(target=dem_so, args=(GIOI_HAN,))
    t1.start(); t2.start()
    t1.join(); t2.join()
    print(f"Chạy 2 thread song song (việc CPU-bound): {time.time() - start:.2f}s")
    print("\n=> Việc CPU-bound KHÔNG nhanh hơn khi multithreading (do GIL của Python),")
    print("   thậm chí chậm hơn 1 chút vì tốn thêm chi phí CONTEXT SWITCHING.")

def concurrency_voi_io_bound():
    print("\n===== Concurrency hiệu quả với việc I/O-bound =====")
    def gia_lap_goi_api(ten, thoi_gian_cho):
        print(f"[{ten}] gửi yêu cầu, bắt đầu CHỜ phản hồi ({thoi_gian_cho}s)...")
        time.sleep(thoi_gian_cho)
        print(f"[{ten}] đã nhận được phản hồi")
    start = time.time()
    gia_lap_goi_api("API-1", 1)
    gia_lap_goi_api("API-2", 1)
    gia_lap_goi_api("API-3", 1)
    print(f"Tuần tự: {time.time() - start:.1f}s\n")
    start = time.time()
    threads = [threading.Thread(target=gia_lap_goi_api, args=(f"API-{i}", 1)) for i in range(1, 4)]
    for t in threads: t.start()
    for t in threads: t.join()
    print(f"Song song: {time.time() - start:.1f}s")
    print("\n=> Với việc I/O-bound, multithreading giúp CPU không phải 'ngồi không' chờ đợi.")

def xem_thread_id():
    print("\n===== Mỗi thread có ID riêng =====")
    def worker(name):
        print(f"[{name}] threading.ident = {threading.get_ident()}")
    threads = [threading.Thread(target=worker, args=(f"Thread-{i}",)) for i in range(3)]
    for t in threads: t.start()
    for t in threads: t.join()
    print(f"[Main] threading.ident = {threading.get_ident()}")

def dem_so_thread_dang_chay():
    print("\n===== Số thread đang hoạt động cùng lúc =====")
    def worker(name, thoi_gian):
        time.sleep(thoi_gian)
    threads = [threading.Thread(target=worker, args=(f"Thread-{i}", 2)) for i in range(4)]
    for t in threads: t.start()
    time.sleep(0.5)
    print(f"Số thread đang hoạt động (kể cả Main): {threading.active_count()}")
    print("Danh sách thread:", [t.name for t in threading.enumerate()])
    for t in threads: t.join()
    print(f"Sau khi tất cả xong, số thread còn lại: {threading.active_count()}")

if __name__ == "__main__":
    chay_xen_ke()
    context_switching_qua_thoi_gian()
    concurrency_voi_io_bound()
    xem_thread_id()
    dem_so_thread_dang_chay()