# Sử dụng python==3.9.12, thêm folder thư viện stellargraph
# Tạo virtual environtment
pip install --user virtualenv
python -m virtualenv venv
venv\Scripts\activate

# để thoát virtual thì chạy lệnh: "deactivate"

# Cài đặt libs
pip install -r requirements2.txt

#chạy chương trình
python main.py

#Hoặc có thể chạy thẳng file colab cho nhanh: DGCNN_MrTuan_fixed.ipynb (nhớ thay đổi chương trình chạy sang GPU-T4)