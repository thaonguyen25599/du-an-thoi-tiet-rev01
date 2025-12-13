from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os 
import requests
import random 

# --- KHẮC PHỤC LỖI CẤU HÌNH VÀ TEMPLATE ---
template_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'templates')
app = Flask(__name__, template_folder=template_dir) 
# -----------------------------------------------------------------

# --- 1. CẤU HÌNH CƠ BẢN ---
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///weather_data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- 2. MÔ HÌNH DATABASE ---
class WeatherRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.String(10), nullable=False, unique=True)
    temperature = db.Column(db.Float, nullable=False)
    humidity = db.Column(db.Float, nullable=False)

# --- 3. LOGIC LẤY DỮ LIỆU & LƯU VÀO DB (Worker sẽ gọi hàm này) ---
def fetch_and_save_weather():
    # Mô phỏng: Thay thế bằng API thực tế sau này
    temp = round(random.uniform(25.0, 35.0), 1)
    humidity = random.randint(60, 95)
    
    current_date_str = datetime.now().strftime("%Y-%m-%d")
    
    existing_record = db.session.execute(db.select(WeatherRecord).filter_by(date=current_date_str)).scalar_one_or_none()
    
    if existing_record:
        print(f"[{datetime.now().strftime('%H:%M:%S')}] Dữ liệu cho hôm nay đã có. Bỏ qua.")
        return

    new_record = WeatherRecord(date=current_date_str, temperature=temp, humidity=humidity)
    db.session.add(new_record)
    db.session.commit()
    print(f"[{datetime.now().strftime('%H:%M:%S')}] ĐÃ LƯU DỮ LIỆU MỚI: {temp}°C, {humidity}%")


# --- 4. ĐỊNH NGHĨA ROUTES & KHỞI TẠO DB ---
@app.before_request
def initialize_database():
    if not os.path.exists('weather_data.db'):
        with app.app_context():
            db.create_all()

@app.route('/')
def index():
    current_data = db.session.execute(db.select(WeatherRecord).order_by(WeatherRecord.id.desc())).scalar_one_or_none()
    history_data = db.session.execute(db.select(WeatherRecord).order_by(WeatherRecord.date.desc())).scalars().all()
    
    next_run = "10:20:00 AM (Worker Service)" 
    
    return render_template('index.html', 
                           current=current_data, 
                           history=history_data,
                           next_run=next_run)

# --- 5. CHẠY ỨNG DỤNG (Chỉ chạy Web Server) ---
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    
    app.run(debug=True)