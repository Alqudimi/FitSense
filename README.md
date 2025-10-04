# Virtual Fitting Room

**Description:**

The Virtual Fitting Room is a web application that uses artificial intelligence to analyze a full-body image and provide accurate body measurements and personalized clothing size recommendations. Images are processed securely and are not stored on servers.

**Key Features:**

*   **AI-Powered Measurement Analysis:** The system calculates key body measurements (such as **shoulder width**, **waist**, **chest**, **hip**, **height**, and **torso length**) using MediaPipe's Pose Estimation technology.
*   **Size Recommendations:** It provides a recommendation for the most suitable clothing size based on an internal size chart covering sizes from XS to XXL.
*   **Modern User Interface:** An interactive and user-friendly front-end, built with React and styled with Tailwind CSS.
*   **Easy Image Upload:** Supports drag-and-drop functionality for uploading full-body images in JPG and PNG formats.

## Technologies Used

The project is built with a separated architecture, featuring a backend for image processing and a frontend for user interaction.

| Component | Core Technologies | Specific Details from the Source |
| :--- | :--- | :--- |
| **Backend** | Python, FastAPI, MediaPipe, OpenCV | Uses FastAPI to create the API, MediaPipe for pose estimation (model\_complexity=2), and OpenCV (cv2) with NumPy (np) for image processing and mathematical calculations. |
| **Frontend** | React, Vite, Tailwind CSS | Built with React and powered by the Vite build tool. It relies on Tailwind CSS, PostCSS, and Autoprefixer for styling. Uses Axios for API communication and `react-dropzone` to handle file uploads. |

## File and Folder Structure

The project follows this structure:

```
├── .gitignore          (Contains exceptions for Python and Node files like __pycache__ and node_modules)
├── backend/            (Backend code - Python)
│ └── main.py           (FastAPI application file for analysis)
├── frontend/           (Frontend code - React)
│ ├── index.html        (Main HTML page)
│ ├── public/
│ └── src/
│ ├── App.jsx         (Main application component)
│ ├── components/
│ │ ├── ImageUpload.jsx (Image upload component)
│ │ └── Results.jsx     (Results display component)
│ ├── index.css
│ └── main.jsx
├── package-lock.json
├── package.json        (Includes Vite run scripts)
├── postcss.config.js   (PostCSS settings, including Tailwind and Autoprefixer)
├── tailwind.config.js  (Content files targeted by Tailwind)
└── vite.config.js      (Vite settings file, including server and proxy settings)
```

## Setup and Running

To set up and run the project locally, follow these steps:

### Prerequisites

1.  Python and its environments (to use FastAPI and MediaPipe).
2.  Node.js and npm (to run the frontend with Vite).

### Backend Setup

The main backend file is `backend/main.py`.

1.  **Running and Configuration:** The backend is run using `uvicorn` on port **8000** and host `0.0.0.0`.
2.  **CORS Setup:** CORS is configured to allow access from any origin (`allow_origins=["*"]`).
3.  **Analysis Function:** The `/analyze` route handles POST requests containing an image file (UploadFile).

> Note: To run the backend, you need to install the mentioned libraries such as `fastapi`, `mediapipe`, `cv2` (OpenCV), `numpy`, and `uvicorn`.

### Frontend Setup

The frontend is a React application run by Vite.

1.  **Libraries and Dependencies:** The project requires dependencies like `@vitejs/plugin-react`, `axios`, `react`, `react-dom`, `react-dropzone`, `tailwindcss`, `postcss`, and `autoprefixer`.
2.  **npm Scripts:** The frontend can be run using the scripts defined in `package.json`:
    *   `npm run dev`: To run the development server (Vite).
    *   `npm run build`: To build the production files.
    *   `npm run preview`: To preview the production build.
3.  **Proxy Configuration:**
    *   The frontend server is set to run on port **5000**.
    *   All requests starting with `/api` (e.g., `/api/analyze`) are proxied to the backend running at `http://localhost:8000`.

## Usage Guidelines and Tips for Best Results

For the most accurate measurements and recommendations, please follow these tips when uploading your photo:

*   **Pose:** Stand straight with your arms slightly away from your body.
*   **Visibility:** Ensure your entire body is clearly visible from head to toe.
*   **Lighting and Background:** Use good lighting and a clear background.
*   **Clothing:** Wear tight-fitting clothes for accurate measurements.

### Analysis Output (Results)

Upon successful analysis of the image, the application will display the following:

1.  **Estimated Measurements:**
    *   Height
    *   Shoulder Width
    *   Chest
    *   Waist
    *   Hip
    *   Torso Length
    *   Calibration Method used.
2.  **Recommended Size:** The suggested size (e.g., S, M, L) and fit notes based on chest, waist, and hip measurements.
3.  **Size Chart Reference:** A detailed table showing the chest, waist, and hip measurement ranges for each size (XS to XXL).

> **Important Note:** The provided measurements are estimates based on AI pose detection, and size recommendations may vary between brands. If the calibration method used is "full\_body\_fallback," the estimates may be less accurate.