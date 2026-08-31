import threading
import time

def main_thread():
    print("\n===== Main thread - tên và cách chạy song song =====")
    def worker():
        print(f"  [Worker] đang chạy trên thread: {threading.current_thread().name}")
        time.sleep(2)
        print("  [Worker] đã xong việc")
    print(f"[Main] đang chạy trên thread: {threading.current_thread().name}")
    t = threading.Thread(target=worker, name="Worker-1")
    t.start()
    print("[Main] vẫn tiếp tục chạy, không hề chờ Worker-1")
    time.sleep(0.5)
    print("[Main] vẫn đang làm việc khác...")
    t.join()
    print("[Main] Worker-1 đã xong, Main kết thúc chương trình")

def sai_main_om_viec_nang():
    print("\n===== SAI - Main thread tự ôm việc nặng =====")
    def tai_du_lieu():
        print("Đang tải dữ liệu...")
        time.sleep(3)
        print("Tải xong!")
    print("Chương trình bắt đầu")
    tai_du_lieu()
    print("Cập nhật giao diện (bị trễ 3 giây)")

def dung_giao_cho_worker():
    print("\n===== ĐÚNG - giao việc nặng cho worker thread =====")
    def tai_du_lieu():
        print("Đang tải dữ liệu (trên worker thread)...")
        time.sleep(3)
        print("Tải xong!")
    print("Chương trình bắt đầu")
    worker = threading.Thread(target=tai_du_lieu)
    worker.start()
    print("Cập nhật giao diện ngay lập tức")
    print("Người dùng vẫn thao tác được bình thường trong lúc chờ tải xong")
    worker.join()
if __name__ == "__main__":
    main_thread()
    sai_main_om_viec_nang()
    dung_giao_cho_worker()