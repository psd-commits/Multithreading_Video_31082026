import threading
import time

def thread_diagram():
    print("\n===== Vòng đời Thread =====")
    def cong_viec():
        print("  [Thread] RUNNABLE -> đang chạy (Running)")
        time.sleep(1)
        print("  [Thread] công việc xong, chuẩn bị kết thúc")
    t = threading.Thread(target=cong_viec)
    print(f"[Main] Trạng thái NEW: is_alive = {t.is_alive()}  (chưa start)")
    t.start()
    print(f"[Main] Vừa start xong -> RUNNABLE: is_alive = {t.is_alive()}")
    t.join()
    print(f"[Main] Sau khi chạy xong -> TERMINATED: is_alive = {t.is_alive()}")

def waiting():
    print("\n===== Vòng đời - WAITING =====")
    condition = threading.Condition()
    def thread_cho():
        with condition:
            print("  [Thread-Cho] đang RUNNABLE, chuẩn bị chờ...")
            print("  [Thread-Cho] -> chuyển sang WAITING (chờ notify, không thời hạn)")
            condition.wait()
            print("  [Thread-Cho] được đánh thức -> quay lại RUNNABLE -> chạy tiếp")
    t = threading.Thread(target=thread_cho)
    t.start()
    time.sleep(1.5)
    print("[Main] Chuẩn bị đánh thức Thread-Cho bằng notify()...")
    with condition:
        condition.notify()
    t.join()
    print("[Main] Thread-Cho đã TERMINATED")

def timed_waiting():
    print("\n===== Vòng đời - TIMED WAITING =====")
    def thread_ngu():
        print("  [Thread-Ngu] đang RUNNABLE")
        print("  [Thread-Ngu] -> chuyển sang TIMED WAITING (sleep 2 giây)")
        time.sleep(2)
        print("  [Thread-Ngu] hết 2 giây -> tự động quay lại RUNNABLE")
    t = threading.Thread(target=thread_ngu)
    t.start()
    t.join()
    print("[Main] Thread-Ngu đã TERMINATED")
    print("\n--- Ví dụ khác: Condition.wait(timeout) ---")
    condition = threading.Condition()
    def thread_cho_co_han():
        with condition:
            print("  [Thread-ChoCoHan] -> TIMED WAITING (chờ tối đa 2 giây)")
            ket_qua = condition.wait(timeout=2)
            if not ket_qua:
                print("  [Thread-ChoCoHan] hết giờ chờ (interval expires) -> quay lại RUNNABLE")
    t2 = threading.Thread(target=thread_cho_co_han)
    t2.start()
    t2.join()

def blocked():
    print("\n===== Vòng đời - BLOCKED =====")
    lock = threading.Lock()
    def worker(name, thoi_gian_giu_lock):
        print(f"  [{name}] muốn vào vùng khóa (RUNNABLE, đang cố giành lock)...")
        with lock:
            print(f"  [{name}] đã giành được lock -> vào vùng khóa (Running)")
            time.sleep(thoi_gian_giu_lock)
            print(f"  [{name}] chuẩn bị rời vùng khóa (nhả lock)")
        print(f"  [{name}] đã rời vùng khóa -> TERMINATED")
    t1 = threading.Thread(target=worker, args=("Thread-A", 2))
    t2 = threading.Thread(target=worker, args=("Thread-B", 0))
    t1.start()
    time.sleep(0.3)
    t2.start() 
    t1.join()
    t2.join()

def tong_hop_vong_doi():
    print("\n===== Tổng hợp - đủ 6 trạng thái =====")
    lock = threading.Lock()
    condition = threading.Condition()
    def thread_chinh():
        print("  [Thread] RUNNABLE -> bắt đầu chạy")
        print("  [Thread] -> TIMED WAITING (sleep 1 giây)")
        time.sleep(1)
        print("  [Thread] hết giờ -> quay lại RUNNABLE")
        print("  [Thread] muốn vào vùng khóa (có thể bị BLOCKED)")
        with lock:
            print("  [Thread] đã giành được lock -> đang chạy trong vùng khóa")
            time.sleep(0.5)
        print("  [Thread] đã rời vùng khóa")
        with condition:
            print("  [Thread] -> WAITING (chờ Main notify, không thời hạn)")
            condition.wait()
            print("  [Thread] được notify -> quay lại RUNNABLE -> chạy nốt")
        print("  [Thread] công việc hoàn tất -> chuẩn bị TERMINATED")
    t = threading.Thread(target=thread_chinh)
    print(f"[Main] Trạng thái NEW (is_alive = {t.is_alive()})")
    with lock:
        t.start()
        print("[Main] đang giữ lock 1.5s để Thread bị BLOCKED khi nó cần lock...")
        time.sleep(1.5)
    print("[Main] đã nhả lock -> Thread hết BLOCKED, giành được lock")
    time.sleep(1)
    print("[Main] chuẩn bị notify để đánh thức Thread đang WAITING...")
    with condition:
        condition.notify()
    t.join()
    print(f"[Main] Thread đã TERMINATED (is_alive = {t.is_alive()})")

if __name__ == "__main__":
    thread_diagram()
    waiting()
    timed_waiting()
    blocked()
    tong_hop_vong_doi()