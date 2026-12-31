# TrafficVisionAI
## Hệ thống phát hiện và phân loại phương tiện giao thông bằng Deep Learning

## 1. Giới thiệu đề tài

TrafficVisionAI là đồ án chuyên ngành tập trung xây dựng hệ thống
phát hiện và phân loại phương tiện giao thông bằng các kỹ thuật
thị giác máy tính và học sâu (Deep Learning).

Dự án hướng đến khả năng nhận diện phương tiện từ hình ảnh,
video và camera, hỗ trợ theo dõi và thống kê lưu lượng giao thông.

Hiện tại dự án đang trong giai đoạn phát triển.

## 2. Mục tiêu dự án

- Phát hiện phương tiện giao thông tự động.
- Phân loại các loại phương tiện.
- Nhận diện phương tiện từ hình ảnh và video.
- Hỗ trợ nhận diện từ camera.
- Theo dõi phương tiện qua từng khung hình.
- Đếm số lượng phương tiện lưu thông.
- Xây dựng giao diện web để hiển thị kết quả.
- Lưu trữ và thống kê dữ liệu nhận diện.

## 3. Các loại phương tiện dự kiến

- Car: Ô tô.
- Motorcycle: Xe máy.
- Bus: Xe buýt.
- Truck: Xe tải.
- Bicycle: Xe đạp.

## 4. Công nghệ sử dụng

| Công nghệ | Mục đích |
|---|---|
| Python | Ngôn ngữ lập trình chính |
| YOLO | Phát hiện phương tiện |
| PyTorch | Huấn luyện mô hình Deep Learning |
| OpenCV | Xử lý hình ảnh và video |
| ByteTrack | Theo dõi phương tiện |
| FastAPI | Xây dựng Backend API |
| HTML, CSS, JavaScript | Xây dựng giao diện web |
| MongoDB | Lưu trữ dữ liệu |
| Git và GitHub | Quản lý mã nguồn |

## 5. Cấu trúc dự án

TrafficVisionAI/
├── backend/       # Xử lý API và logic hệ thống
├── frontend/      # Giao diện website
├── training/      # Huấn luyện mô hình
├── dataset/       # Dữ liệu huấn luyện và kiểm thử
├── docs/          # Tài liệu đồ án
├── test.py        # Kiểm tra môi trường
├── requirements.txt
└── README.md

## 6. Môi trường phát triển

- Python 3.14.11
- PyTorch 2.14.1
- CUDA 13.0
- NVIDIA GeForce RTX 4050 Laptop GPU
- Visual Studio Code
- Git

## 7. Trạng thái dự án

- [x] Thiết lập môi trường Python.
- [x] Cài đặt PyTorch và kiểm tra GPU.
- [x] Cài đặt YOLO và OpenCV.
- [x] Thiết lập FastAPI và các thư viện hỗ trợ.
- [x] Khởi tạo Git và GitHub repository.
- [ ] Thu thập và chuẩn bị dataset.
- [ ] Huấn luyện mô hình nhận diện phương tiện.
- [ ] Xây dựng Backend.
- [ ] Xây dựng giao diện Frontend.
- [ ] Tích hợp nhận diện hình ảnh, video và camera.
- [ ] Xây dựng chức năng theo dõi và đếm phương tiện.
- [ ] Kiểm thử và hoàn thiện hệ thống.

## 8. Thông tin repository

GitHub:
https://github.com/bffrin-pixel/TrafficVisionAI