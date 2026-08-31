import threading
import time
import queue
from concurrent.futures import ThreadPoolExecutor

def F1_vong_doi_worker():
    print("\n===== Vòng đời Worker thread =====")
    def worker_task():
        print("  [Worker] RUNNABLE -> bắt đầu chạy, độc lập với Main")
        time.sleep(1.5)
        print("  [Worker] đã xong việc -> chuẩn bị TERMINATED")
    w = threading.Thread(target=worker_task, name="Worker-1")
    print(f"[Main] Worker vừa tạo (NEW): is_alive = {w.is_alive()}")
    w.start()
    print(f"[Main] Worker vừa start (RUNNABLE): is_alive = {w.is_alive()}")
    for i in range(3):
        print(f"[Main] vẫn đang làm việc riêng, bước {i}")
        time.sleep(0.4)
    print(f"[Main] Worker lúc này vẫn đang chạy nền: is_alive = {w.is_alive()}")
    w.join()
    print(f"[Main] Worker đã TERMINATED: is_alive = {w.is_alive()}")

def co_che_giao_tiep_qua_queue():
    print("\n===== Cơ chế Worker giao tiếp với Main qua Queue =====")
    hang_doi_ket_qua = queue.Queue()
    def worker(ten, thoi_gian, hang_doi):
        print(f"  [{ten}] đang xử lý...")
        time.sleep(thoi_gian)
        hang_doi.put(f"Kết quả từ {ten}")
        print(f"  [{ten}] đã đẩy kết quả vào hàng đợi")
    workers = [threading.Thread(target=worker, args=(f"Worker-{i}", 1 + i * 0.3, hang_doi_ket_qua))
               for i in range(1, 4)]
    for w in workers: w.start()
    print("[Main] không cần join() ngay, vừa làm việc khác vừa 'lấy' kết quả khi có")
    for _ in range(3):
        ket_qua = hang_doi_ket_qua.get()
        print(f"[Main] vừa nhận được: {ket_qua}")
    for w in workers: w.join()

def nhieu_worker_song_song():
    print("\n===== Nhiều Worker được Scheduler luân phiên cấp CPU =====")
    def worker(ten):
        for buoc in range(3):
            print(f"  [{ten}] đang xử lý bước {buoc}")
            time.sleep(0.3)
    danh_sach_worker = [threading.Thread(target=worker, args=(f"Worker-{i}",)) for i in range(1, 4)]
    for w in danh_sach_worker: w.start()
    for w in danh_sach_worker: w.join()

def non_daemon_worker():
    print("\n===== Worker thường (non-daemon) - Main phải CHỜ =====")
    def worker_nen():
        print("  [Worker-Thuong] bắt đầu chạy nền (mất 2 giây)")
        time.sleep(2)
        print("  [Worker-Thuong] đã hoàn tất công việc")
    w = threading.Thread(target=worker_nen)
    w.start()
    print("[Main] code của Main đã chạy xong hết")
    print("[Main] nhưng chương trình KHÔNG thoát hẳn cho tới khi Worker-Thuong xong việc")
    w.join()
    print("[Main] Worker-Thuong đã xong, chương trình mới thực sự kết thúc")

def daemon_worker():
    print("\n===== Daemon Worker - bị hủy ngang khi Main kết thúc =====")
    def worker_nen_vo_han():
        dem = 0
        while True:
            print(f"  [Worker-Daemon] đang chạy nền... (lần {dem})")
            dem += 1
            time.sleep(0.5)
    w = threading.Thread(target=worker_nen_vo_han)
    w.daemon = True
    w.start()
    print("[Main] để Worker-Daemon chạy nền 2 giây rồi Main sẽ kết thúc...")
    time.sleep(2)
    print("[Main] Main kết thúc TẠI ĐÂY -> Worker-Daemon bị hủy ngang, dù chạy vòng lặp vô hạn")

def co_che_thread_pool():
    print("\n===== Cơ chế hoạt động bên trong Thread Pool =====")
    def xu_ly(id_viec):
        ten_worker = threading.current_thread().name
        print(f"  [{ten_worker}] đang nhận và xử lý việc số {id_viec}")
        time.sleep(0.8)
        return f"Việc {id_viec} xong bởi {ten_worker}"
    with ThreadPoolExecutor(max_workers=2) as pool:
        ket_qua = pool.map(xu_ly, range(1, 7))
    for r in ket_qua:
        print(" ->", r)

if __name__ == "__main__":
    F1_vong_doi_worker()
    co_che_giao_tiep_qua_queue()
    nhieu_worker_song_song()
    non_daemon_worker()
    daemon_worker()
    co_che_thread_pool()