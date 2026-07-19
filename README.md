# Image Segmentation API

A robust backend service built with **FastAPI** for digital image processing, providing efficient, real-time image segmentation capabilities.

## 🛠️ Tech Stack

- **Backend Framework:** [FastAPI](https://fastapi.tiangolo.com/)
- **Image Processing:** [OpenCV](https://opencv.org/)
- **Data Handling:** NumPy
- **Server:** Uvicorn

## 🚀 Segmentation Techniques

This API supports the following segmentation algorithms:

- **Otsu Thresholding:** Statistical-based automated thresholding.
- **Iterative Thresholding:** Optimized threshold calculation through iterative approximation.
- **Multilevel Thresholding:** Intensity-based range segmentation (150-200).
- **Canny Edge Detection:** Precise edge detection utilizing the Canny algorithm.
- **Binary Thresholding:** Basic binary image segmentation (threshold set to 100).

## ⚙️ Installation

1.  **Clone the Repository:**

    ```bash
    git clone https://github.com/wagi1922/Segmentasi.git
    cd Segmentasi
    ```

2.  **Configure Virtual Environment:**

    ```bash
    python -m venv .venv
    .venv\Scripts\activate
    ```

    _Note: If you encounter an "Execution Policy" error on Windows, execute the following command in PowerShell (Run as Administrator):_

    ```powershell
    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
    ```

3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## 🚀 Usage

1.  **Launch Backend:**

    ```bash
    fastapi dev main.py
    ```

    The API will be hosted at `http://127.0.0.1:8000`. You can access the auto-generated API documentation (Swagger UI) at `http://127.0.0.1:8000/docs`.

2.  **Launch Frontend:**
    Open your frontend HTML file using the **Live Server** extension in Visual Studio Code.

## 📡 API Endpoint

- **POST** `/segmentasi`
    - **Form Data:**
        - `file`: (Image file)
        - `technique`: (String: `otsu`, `iterative`, `multilevel`, `canny`, or `binary`)

---

_This project is engineered with a focus on backend image processing efficiency._
