## User Guide for the Virtual Fitting Room

### 1. Introduction to the Application

The **"Virtual Fitting Room"** is a web-based tool that uses artificial intelligence to analyze a full-body image and provide estimated measurements and clothing size recommendations.

The primary goal of the application is to help users determine their measurements with high accuracy without needing a traditional measuring tape.

### 2. User Interface and Uploading

When you open the application (which is displayed via the main `frontend/index.html` file and run by the `App.jsx` component), you will find a user interface designed for uploading a single full-body image.

**Upload Screen (`ImageUpload.jsx`):**

This screen displays a welcome message encouraging you to **"Upload a full-body photo for AI-powered body measurements and personalized size recommendations."**

**Available Upload Methods:**

1.  **Drag & drop:** You can drag and drop the image directly into the designated area.
2.  **Click to upload:** Click on the designated area to open the file browser.

**Supported Formats:**

The application supports images in **JPG** and **PNG** formats (with a maximum size of 10MB).

### 3. Guidelines for Best Results

To ensure you get the most accurate measurements from the AI-powered Pose Detection system, please follow these tips when taking and uploading your photo:

*   **Pose:** Stand **straight** with your **arms slightly away from your body**.
*   **Visibility:** Make sure your **entire body is visible**, from head to toe.
*   **Lighting and Background:** Use **good lighting** and a **clear background**.
*   **Clothing:** It is recommended to **wear tight-fitting clothes** for accurate measurements.

### 4. The Analysis Process

1.  **Starting the Analysis:** Once the image is selected, the application displays a temporary preview thumbnail, and the analysis process begins. A message will be displayed: "**Analyzing your photo... This may take a few moments.**"
2.  **Data Submission:** The frontend (using `axios`) sends the image as a file (`multipart/form-data`) to the `/api/analyze` route in the backend.
    *   **Security Note:** Your images are processed securely and are never stored on the project's servers.
3.  **Backend Processing:** The FastAPI application uses MediaPipe to detect the body pose and identify key points (such as shoulders, hips, nose, and ankles). The measurements are then calculated in centimeters based on various calibration methods (relying on head width, torso length, shoulder width, or as a fallback, calibrating based on the full body height).
4.  **Error Display:** If no person is detected in the image, a calibration error occurs, or the analysis fails, a clear error message will be displayed to the user (e.g., "No person detected in the image. Please upload a clear, full-body photo.").

### 5. Displaying Results and Recommendations

After a successful analysis, the results are displayed in the `Results.jsx` component.

**Estimated Measurements:**

The key measurements estimated using AI are displayed:

| Measurement | Unit | Emoji |
| :--- | :--- | :--- |
| **Height** | cm | 📏 |
| **Shoulder Width** | cm | ↔️ |
| **Chest** | cm | 👕 |
| **Waist** | cm | ⭕ |
| **Hip** | cm | 📐 |
| **Torso Length** | cm | 📊 |

**Important Note on Accuracy:**
The measurements are based on AI estimations. If the calibration method used is "full_body_fallback," a warning note may appear stating that the measurements are estimates using standard ratios and recommending clear visibility of the head and upper body for better accuracy.

**Recommended Size:**

The application provides an immediate recommendation for the most suitable size based on chest, waist, and hip measurements.

*   **Available Sizes in the Size Chart:** XS, S, M, L, XL, XXL.
*   **Fit Notes:** Notes are provided to explain the recommended size based on your specific chest, waist, and hip measurements (e.g., "Based on chest: Xcm, waist: Ycm, hip: Zcm").

**Size Chart Reference:**

To allow you to review the recommendation, the application displays a reference table showing the measurement ranges (chest, waist, hip) for each size.

| Size | Chest (cm) | Waist (cm) | Hip (cm) |
| :--- | :--- | :--- | :--- |
| XS | 76 - 86 | 61 - 71 | 84 - 94 |
| S | 86 - 96 | 71 - 81 | 94 - 104 |
| M | 96 - 106 | 81 - 91 | 104 - 114 |
| L | 106 - 116 | 91 - 101 | 114 - 124 |
| XL | 116 - 126 | 101 - 111 | 124 - 134 |
| XXL | 126 - 140 | 111 - 125 | 134 - 148 |

### 6. Reuse

If you wish to analyze a new image, you can click the **"Upload New Photo"** button, which resets the application's state to enable another image upload.