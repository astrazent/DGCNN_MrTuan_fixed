Chắc chắn rồi! Dưới đây là một tệp README.md chi tiết và chuyên nghiệp cho dự án OccupationalDiseaseWebAPI. Tệp này giải thích rõ ràng về mục đích, công nghệ, cấu trúc, cách cài đặt và cách sử dụng API.

Bạn có thể sao chép toàn bộ nội dung dưới đây và dán vào tệp README.md trong thư mục gốc của dự án trên GitHub.

Occupational Disease Web API 🩺

![alt text](https://img.shields.io/badge/.NET-8.0-blueviolet)
![alt text](https://img.shields.io/badge/EF%20Core-8.0-blue)
![alt text](https://img.shields.io/badge/Database-SQL%20Server-red)
![alt text](https://img.shields.io/badge/License-MIT-green)

Đây là mã nguồn cho backend Web API của ứng dụng Dự báo Bệnh nghề nghiệp. API này được xây dựng bằng ASP.NET Core, có nhiệm vụ quản lý dữ liệu và cung cấp khả năng dự báo bệnh bằng cách tích hợp một mô hình Trí tuệ Nhân tạo (AI), cụ thể là mô hình DGCNN (Dynamic Graph CNN).

🌟 Giới thiệu dự án

Dự án này cung cấp một hệ thống backend mạnh mẽ cho phép:

Quản lý thông tin bệnh nhân và các dữ liệu liên quan.

Cung cấp một API endpoint để nhận dữ liệu đầu vào và trả về kết quả dự báo bệnh nghề nghiệp từ mô hình AI đã được huấn luyện trước.

Làm nền tảng cho một giao diện người dùng (frontend) có thể tương tác để thực hiện các chức năng dự báo.

✨ Các tính năng chính

Quản lý dữ liệu: Cung cấp các API tuân thủ theo chuẩn RESTful để thực hiện các thao tác CRUD (Tạo, Đọc, Cập nhật, Xóa) đối với các thực thể như Bệnh nhân, Bệnh nghề nghiệp, v.v.

API Dự báo: Một endpoint chuyên dụng (/api/predict) để nhận thông tin đầu vào và trả về kết quả dự báo từ mô hình DGCNN.

Tài liệu API tự động: Tích hợp Swagger (OpenAPI) để tạo ra một giao diện trực quan, cho phép người dùng và lập trình viên dễ dàng khám phá và thử nghiệm các endpoint của API.

Kiến trúc linh hoạt: Sử dụng kiến trúc Repository Pattern và Service Layer để tách biệt logic nghiệp vụ, logic truy cập dữ liệu và controller, giúp mã nguồn dễ bảo trì và mở rộng.

🚀 Công nghệ sử dụng

Backend:

.NET 8 - Framework chính để xây dựng ứng dụng.

ASP.NET Core Web API - Để xây dựng các API RESTful.

Entity Framework Core 8 - ORM để tương tác với cơ sở dữ liệu.

Cơ sở dữ liệu:

Microsoft SQL Server - Hệ quản trị cơ sở dữ liệu.

Tài liệu API:

Swashbuckle.AspNetCore - Tự động tạo tài liệu Swagger UI.

Mô hình AI:

Tích hợp mô hình DGCNN (có thể thông qua một tệp .onnx hoặc gọi một dịch vụ Python riêng).

📂 Cấu trúc dự án

Dự án được tổ chức theo cấu trúc tiêu chuẩn của một ứng dụng ASP.NET Core sạch:

code
Code
download
content_copy
expand_less

OccupationalDiseaseWebAPI/
├── Controllers/        # Chứa các API controllers, xử lý các HTTP request.
├── Data/               # Chứa DbContext và các file migrations của Entity Framework Core.
├── DTOs/               # (Data Transfer Objects) - Các đối tượng dùng để truyền dữ liệu giữa client và server.
├── Migrations/         # Các file migration được EF Core tự động tạo ra.
├── Models/             # Chứa các lớp thực thể (entities) ánh xạ với các bảng trong cơ sở dữ liệu.
├── Services/           # Chứa logic nghiệp vụ của ứng dụng (ví dụ: PredictionService).
├── AIModel/            # (Đề xuất) Thư mục chứa file mô hình AI đã huấn luyện (ví dụ: model.onnx).
├── appsettings.json    # Tệp cấu hình của ứng dụng (chuỗi kết nối, logging, v.v.).
├── Program.cs          # Tệp khởi tạo và cấu hình ứng dụng.
└── OccupationalDiseaseWebAPI.sln # File solution của Visual Studio.
⚙️ Hướng dẫn cài đặt và chạy dự án

Để chạy dự án này trên máy cục bộ của bạn, hãy làm theo các bước sau.

1. Yêu cầu cần có

Git

.NET 8 SDK

Microsoft SQL Server (phiên bản Express, Developer hoặc đầy đủ).

Một IDE như Visual Studio 2022 hoặc Visual Studio Code.

2. Các bước cài đặt

Bước 1: Sao chép (Clone) mã nguồn
Mở terminal và chạy lệnh sau:

code
Bash
download
content_copy
expand_less
IGNORE_WHEN_COPYING_START
IGNORE_WHEN_COPYING_END
git clone https://github.com/Foacto/OccupationalDiseaseWebAPI.git
cd OccupationalDiseaseWebAPI

Bước 2: Cấu hình chuỗi kết nối cơ sở dữ liệu

Mở tệp appsettings.json.

Tìm đến mục ConnectionStrings.

Chỉnh sửa chuỗi DefaultConnection để trỏ đến máy chủ SQL Server của bạn.

Ví dụ cho SQL Server LocalDB (thường đi kèm với Visual Studio):

code
Json
download
content_copy
expand_less
IGNORE_WHEN_COPYING_START
IGNORE_WHEN_COPYING_END
"ConnectionStrings": {
  "DefaultConnection": "Server=(localdb)\\mssqllocaldb;Database=OccupationalDiseaseDb;Trusted_Connection=True;MultipleActiveResultSets=true"
}

Ví dụ cho một máy chủ SQL Server đầy đủ:

code
Json
download
content_copy
expand_less
IGNORE_WHEN_COPYING_START
IGNORE_WHEN_COPYING_END
"ConnectionStrings": {
  "DefaultConnection": "Server=TEN_MAY_CHU_CUA_BAN;Database=OccupationalDiseaseDb;User Id=TEN_NGUOI_DUNG;Password=MAT_KHAU;TrustServerCertificate=True"
}

Bước 3: Cập nhật cơ sở dữ liệu
Dự án sử dụng EF Core Migrations để tạo và cập nhật schema của cơ sở dữ liệu. Mở terminal trong thư mục gốc của dự án và chạy lệnh sau:

code
Bash
download
content_copy
expand_less
IGNORE_WHEN_COPYING_START
IGNORE_WHEN_COPYING_END
dotnet ef database update

Lệnh này sẽ tạo cơ sở dữ liệu có tên OccupationalDiseaseDb (hoặc tên bạn đã đặt) và tất cả các bảng cần thiết.

Bước 4: Chạy ứng dụng

Sử dụng Visual Studio:

Mở tệp OccupationalDiseaseWebAPI.sln.

Nhấn phím F5 hoặc nút "Start Debugging" màu xanh lá.

Sử dụng dòng lệnh:
Mở terminal và chạy lệnh:

code
Bash
download
content_copy
expand_less
IGNORE_WHEN_COPYING_START
IGNORE_WHEN_COPYING_END
dotnet run

Sau khi chạy thành công, ứng dụng sẽ khởi động. Một trình duyệt sẽ tự động mở trang Swagger UI tại địa chỉ như https://localhost:7123/swagger (cổng có thể khác).

🕹️ Sử dụng API

Khi ứng dụng đang chạy, bạn có thể sử dụng giao diện Swagger UI để khám phá và tương tác với các API endpoint.

Endpoint quan trọng nhất: Dự báo

URL: POST /api/predict

Mô tả: Nhận dữ liệu của một bệnh nhân (hoặc các đặc trưng đã chọn) và trả về kết quả dự báo từ mô hình DGCNN.

Request Body (Ví dụ):

code
Json
download
content_copy
expand_less
IGNORE_WHEN_COPYING_START
IGNORE_WHEN_COPYING_END
{
  "namSinh": 1990,
  "canNang": 70.5,
  "chieuCao": 1.75,
  "tinh": "Hanoi"
}

Response Body (Ví dụ):

code
Json
download
content_copy
expand_less
IGNORE_WHEN_COPYING_START
IGNORE_WHEN_COPYING_END
{
  "predictedDisease": "Bệnh bụi phổi silic",
  "confidenceScore": 0.9866
}
🤝 Đóng góp

Nếu bạn muốn đóng góp cho dự án, vui lòng fork repository và tạo một pull request. Mọi đóng góp, từ sửa lỗi đến thêm tính năng mới, đều được hoan nghênh.

Fork a project

Tạo một branch mới (git checkout -b feature/AmazingFeature)

Commit các thay đổi của bạn (git commit -m 'Add some AmazingFeature')

Push lên branch (git push origin feature/AmazingFeature)

Mở một Pull Request

📜 Giấy phép

Dự án này được cấp phép theo Giấy phép MIT. Xem tệp LICENSE để biết thêm chi tiết.