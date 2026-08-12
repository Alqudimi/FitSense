# Project documentation

## Overview

FitSense is a virtual fitting-room web application. The backend uses Python/FastAPI, MediaPipe, OpenCV, and NumPy to analyze full-body images and estimate body measurements; the frontend uses React, Vite, Tailwind CSS, Axios, and `react-dropzone`.

## Local development

Install Python dependencies for `backend/`, install frontend dependencies with npm, start the FastAPI service on port 8000, and start the Vite frontend using the scripts in `package.json`. The Vite configuration proxies API requests to the backend.

## Analysis contract

The backend exposes an image-analysis route that accepts an uploaded image and returns estimated measurements and size guidance. Validate file type, dimensions, and upload size before processing. Keep the measurement model and size chart versioned.

## Privacy and limitations

Images and derived body measurements are sensitive personal data. Do not retain uploads unless explicitly required, secure transport and storage, restrict CORS, and present results as estimates rather than medical or guaranteed sizing measurements.
