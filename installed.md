## Project Installation and Operation Guide

This project requires running two separate services: a backend for AI processing and a frontend for user interaction.

### Prerequisites

You need to have the following environments and software installed on your system:

1.  **Python 3.x:** To run the backend (FastAPI/MediaPipe).
2.  **Node.js and npm/Yarn/pnpm:** To run the frontend (React/Vite).

### 1. Backend Setup

The backend relies on a Python environment to process images and calculate measurements using AI.

**Main File Path:** `backend/main.py`.

#### A. Installing Libraries

The necessary Python libraries must be installed to run `main.py`. These libraries include:

*   **FastAPI:** To create the API.
*   **MediaPipe:** For Pose Estimation.
*   **OpenCV (`cv2`) and NumPy (`np`):** For matrix and image processing and calculations.
*   **Pillow (PIL):** For handling images.
*   **Uvicorn:** For the ASGI web server.

**Suggested Installation Steps (using a virtual environment):**

1.  Navigate to the project's root directory.
2.  Create and activate a Python virtual environment.
3.  Install the libraries mentioned above.

#### B. Running the Backend (FastAPI)

The FastAPI application is run using `uvicorn`:

*   **Port and Interface:** The server runs on host `0.0.0.0` and port **8000**.

```bash
# Assuming you are in the project's root directory
uvicorn backend.main:app --host 0.0.0.0 --port 8000
```

Once running, the primary API endpoint should be available at `http://localhost:8000/`.

### 2. Frontend Setup

The frontend is based on React and is built and run using Vite.

**Main File Paths:** The files are located in the `frontend/` folder (e.g., `index.html` and `src/App.jsx`).

#### A. Installing Dependencies

The frontend relies on Node.js dependencies. The list can be found in the `package.json` file:

1.  Navigate to the project's root directory.
2.  Install the dependencies using your preferred package manager:

```bash
npm install
# or
yarn install
# or
pnpm install
```

**Core dependencies include:**

*   `react` and `react-dom`.
*   `vite` and `@vitejs/plugin-react`.
*   `tailwindcss`, `postcss`, and `autoprefixer` (used for styling).
*   `axios` (for API communication).
*   `react-dropzone` (for image uploading).

#### B. Proxy Configuration

The `vite.config.js` file is pre-configured to connect the frontend with the backend:

*   **Development Server (Vite):** Runs on port **5000**.
*   **API Forwarding:** Any request starting with `/api` is proxied to the backend running at `http://localhost:8000`.

#### C. Running the Frontend

The Vite development server can be started using the `dev` script specified in `package.json`:

1.  Ensure the backend is running (Step 1).
2.  Run the frontend server:

```bash
npm run dev
# or
yarn dev
# or
pnpm dev
```

This command will start the application on port **5000**, and it will typically be available in your browser at: `http://localhost:5000/`.

### 3. Production Settings

If you plan to deploy the application, static production files can be generated:

#### A. Building Frontend Files

You can use the `build` script to create production-ready files:

```bash
npm run build
# or
yarn build
```

*   **Output Location:** The build outputs are placed in the `../dist` folder (in the root directory).
*   **Note:** The build outputs (`dist/` and `.vite/`) are ignored by the `.gitignore` file.

#### B. Previewing the Production Build

The local build can be previewed using the `preview` script:

```bash
npm run preview
```