from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os

# 1. Cấu hình Ứng dụng
app = Flask(__name__)
# Thiết lập đường dẫn database SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///game_scores.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# 2. Định nghĩa Mô hình Database (Bảng DiemSo)
class DiemSo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    ten_nguoi_choi = db.Column(db.String(80), nullable=False)
    so_lan_thang = db.Column(db.Integer, default=0)
    
    def __repr__(self):
        return f"<DiemSo {self.ten_nguoi_choi} - {self.so_lan_thang}>"

# 3. Hàm khởi tạo Database
def tao_database_lan_dau():
    # Kiểm tra nếu database chưa tồn tại
    if not os.path.exists('game_scores.db'):
        with app.app_context():
            db.create_all()
            print("Đã tạo database 'game_scores.db' thành công!")

# 4. Route chính: Thêm (POST) và Hiển thị (GET)
@app.route('/', methods=['GET', 'POST'])
def leaderboard():
    if request.method == 'POST':
        # Xử lý khi người dùng gửi form (Thêm điểm)
        ten = request.form['ten_nguoi_choi']
        diem = int(request.form['so_lan_thang'])
        
        diem_moi = DiemSo(ten_nguoi_choi=ten, so_lan_thang=diem)
        
        db.session.add(diem_moi)
        db.session.commit()
        
        return redirect(url_for('leaderboard'))

    # Xử lý khi tải trang (Hiển thị điểm)
    bang_diem = DiemSo.query.order_by(DiemSo.so_lan_thang.desc()).all()
    
    return render_template('leaderboard.html', bang_diem=bang_diem)

# 5. Route Xóa (Delete)
# Nhận ID của điểm cần xóa thông qua URL (ví dụ: /delete/5)
@app.route('/delete/<int:score_id>', methods=['POST'])
def xoa_diem(score_id):
    # Tìm đối tượng điểm trong database bằng ID
    diem_can_xoa = DiemSo.query.get_or_404(score_id)
    
    # Thực hiện xóa và lưu thay đổi
    db.session.delete(diem_can_xoa)
    db.session.commit()
    
    # Chuyển hướng trở lại trang chính
    return redirect(url_for('leaderboard'))

# 6. Khởi chạy Ứng dụng
if __name__ == '__main__':
    tao_database_lan_dau()
    app.run(debug=True)