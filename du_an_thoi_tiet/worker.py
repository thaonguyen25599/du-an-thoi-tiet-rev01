# Tác vụ này chạy độc lập với web server
from app import db, app, fetch_and_save_weather # Import hàm và đối tượng từ app.py
from apscheduler.schedulers.background import BackgroundScheduler
import atexit
from datetime import datetime
import time
import os

print("--- Khởi động Worker (Lập lịch) ---")

def start_scheduler():
    scheduler = BackgroundScheduler()

    # Định nghĩa tác vụ chạy hàng ngày vào lúc 10:20 AM
    scheduler.add_job(
        func=fetch_and_save_weather,
        trigger='cron',
        hour='10', 
        minute='20', 
        id='weather_job',
        replace_existing=True
    )

    scheduler.start()
    print(f"Scheduler đã khởi động. Lần chạy tiếp theo: {scheduler.get_jobs()[0].next_run_time.strftime('%H:%M:%S %d/%m')}")

    # Giữ worker chạy liên tục
    try:
        while True:
            time.sleep(2)
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()

if __name__ == '__main__':
    # Đảm bảo database đã được tạo trước khi worker chạy
    with app.app_context():
        if not os.path.exists('weather_data.db'):
             db.create_all()
    
    start_scheduler()