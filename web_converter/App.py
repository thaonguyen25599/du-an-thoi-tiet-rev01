from flask import Flask, render_template, request

# Khởi tạo ứng dụng Flask
app = Flask(__name__)

# Định nghĩa Route: Trang chủ '/'
# methods=['GET', 'POST'] cho phép trang xử lý cả hiển thị (GET) và gửi form (POST)
@app.route('/', methods=['GET', 'POST'])
def index():
    # ------------------
    # A. Xử lý khi người dùng gửi form (POST REQUEST)
    # ------------------
    if request.method == 'POST':
        try:
            # Lấy dữ liệu từ form (name='kilogram' trong HTML)
            kg = float(request.form['kilogram'])
            
            # Logic Python: Chuyển đổi kg sang lbs
            lbs = kg * 2.20462
            
            # Trả về trang index.html kèm theo kết quả tính toán
            # ket_qua là tên biến sẽ được sử dụng trong file HTML
            return render_template('index.html', ket_qua=f"{kg} kg = {lbs:.2f} lbs")
        
        except ValueError:
            # Xử lý nếu người dùng nhập chữ thay vì số
            return render_template('index.html', ket_qua="Lỗi: Vui lòng nhập một số hợp lệ!")
    
    # ------------------
    # B. Lần đầu truy cập trang (GET REQUEST)
    # ------------------
    # Chỉ hiển thị trang index.html ban đầu (không có kết quả)
    return render_template('index.html', ket_qua="Nhập số cân nặng (kg) và bấm nút.")

# Chạy ứng dụng
if __name__ == '__main__':
    # debug=True giúp Flask tự động khởi động lại khi bạn sửa code
    app.run(debug=True)