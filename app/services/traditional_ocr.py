import os
import cv2
import numpy as np 
import easyocr

# Khởi tạo EasyOCR Reader hỗ trợ tiếng việt và tiếng anh
# gpu = False để chạy mượt trên cpu cloud
reader = easyocr.Reader(["vi", "en"],gpu=False)

def preprocess_image_cv2(image_path: str) -> np.ndarray:
    """
    Pipeline Tiền xử lý ảnh chuẩn xử lý ảnh số:
    1. Đọc ảnh BRG
    2. Chuyển sang ảnh xám
    3. Khử nhiễu Gaussian 
    4. Nhị phân hóa với Otsu 
    """
    
    # 1. Đọc ảnh
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Khong the doc file anh {image_path}")

    # 2. Chuyển sang ảnh xám
    
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # 3. Khử nhiễu Gaussian 
    blurred = cv2.GaussianBlur(gray, (5,5), 0)
    # 4. Phân ngưỡng tự động với Otsu
    _, thresh = cv2.threshold(blurred, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    
    return thresh


def extract_with_traditional_orc(image_path) -> str:
    """
    Đầu ra của luồng xử lý OCR truyền thống
    
    """
    
    # Bước 1: Chạy tiền xử lý ảnh
    processed_img = preprocess_image_cv2(image_path)
    
    
    # Bước 2: Truyền ảnh đã xử lý vào EasyOCR
    # EasyOCR chấp nhận ảnh đầu vào là ma trận numpy
    results = reader.readtext(processed_img, detail=0)
    
    # Bước 3: Ghép các dòng chữ đọc được thành văn bản 
    extracted_text = "\n".join(results)
    return extracted_text.strip()