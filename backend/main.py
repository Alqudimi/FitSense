from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import mediapipe as mp
import cv2
import numpy as np
from PIL import Image
import io
import os
from typing import Dict, List, Tuple
import traceback

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

mp_pose = mp.solutions.pose
pose = mp_pose.Pose(
    static_image_mode=True,
    model_complexity=2,
    enable_segmentation=False,
    min_detection_confidence=0.5
)

def calculate_distance(point1: Tuple[float, float], point2: Tuple[float, float]) -> float:
    return np.sqrt((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)

def calculate_measurements(landmarks, image_width: int, image_height: int) -> Dict:
    left_shoulder = (landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].x * image_width,
                     landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].y * image_height)
    right_shoulder = (landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].x * image_width,
                      landmarks[mp_pose.PoseLandmark.RIGHT_SHOULDER.value].y * image_height)
    
    left_hip = (landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].x * image_width,
                landmarks[mp_pose.PoseLandmark.LEFT_HIP.value].y * image_height)
    right_hip = (landmarks[mp_pose.PoseLandmark.RIGHT_HIP.value].x * image_width,
                 landmarks[mp_pose.PoseLandmark.RIGHT_HIP.value].y * image_height)
    
    left_ankle = (landmarks[mp_pose.PoseLandmark.LEFT_ANKLE.value].x * image_width,
                  landmarks[mp_pose.PoseLandmark.LEFT_ANKLE.value].y * image_height)
    right_ankle = (landmarks[mp_pose.PoseLandmark.RIGHT_ANKLE.value].x * image_width,
                   landmarks[mp_pose.PoseLandmark.RIGHT_ANKLE.value].y * image_height)
    
    nose = (landmarks[mp_pose.PoseLandmark.NOSE.value].x * image_width,
            landmarks[mp_pose.PoseLandmark.NOSE.value].y * image_height)
    
    left_ear = (landmarks[mp_pose.PoseLandmark.LEFT_EAR.value].x * image_width,
                landmarks[mp_pose.PoseLandmark.LEFT_EAR.value].y * image_height)
    right_ear = (landmarks[mp_pose.PoseLandmark.RIGHT_EAR.value].x * image_width,
                 landmarks[mp_pose.PoseLandmark.RIGHT_EAR.value].y * image_height)
    
    left_knee = (landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].x * image_width,
                 landmarks[mp_pose.PoseLandmark.LEFT_KNEE.value].y * image_height)
    right_knee = (landmarks[mp_pose.PoseLandmark.RIGHT_KNEE.value].x * image_width,
                  landmarks[mp_pose.PoseLandmark.RIGHT_KNEE.value].y * image_height)
    
    shoulder_width_px = calculate_distance(left_shoulder, right_shoulder)
    hip_width_px = calculate_distance(left_hip, right_hip)
    
    body_height_px = calculate_distance(
        ((left_ankle[0] + right_ankle[0]) / 2, (left_ankle[1] + right_ankle[1]) / 2),
        nose
    )
    
    head_width_px = calculate_distance(left_ear, right_ear)
    
    torso_height_px = calculate_distance(
        ((left_shoulder[0] + right_shoulder[0]) / 2, (left_shoulder[1] + right_shoulder[1]) / 2),
        ((left_hip[0] + right_hip[0]) / 2, (left_hip[1] + right_hip[1]) / 2)
    )
    
    if head_width_px > 5:
        avg_head_width_cm = 15.0
        pixels_per_cm = head_width_px / avg_head_width_cm
        calibration_method = "head_width"
    elif torso_height_px > 10:
        avg_torso_height_cm = 60.0
        pixels_per_cm = torso_height_px / avg_torso_height_cm
        calibration_method = "torso_height"
    elif shoulder_width_px > 5:
        avg_shoulder_width_cm = 40.0
        pixels_per_cm = shoulder_width_px / avg_shoulder_width_cm
        calibration_method = "shoulder_width"
    elif body_height_px > 50:
        avg_body_height_cm = 170.0
        pixels_per_cm = body_height_px / avg_body_height_cm
        calibration_method = "full_body_fallback"
    else:
        raise ValueError("Unable to calibrate measurements. Please ensure the full body is clearly visible in the photo.")
    
    height_cm = body_height_px / pixels_per_cm
    shoulder_width_cm = shoulder_width_px / pixels_per_cm
    hip_width_cm = hip_width_px / pixels_per_cm
    
    torso_length_px = calculate_distance(
        ((left_shoulder[0] + right_shoulder[0]) / 2, (left_shoulder[1] + right_shoulder[1]) / 2),
        ((left_hip[0] + right_hip[0]) / 2, (left_hip[1] + right_hip[1]) / 2)
    )
    torso_length_cm = torso_length_px / pixels_per_cm
    
    chest_cm = shoulder_width_cm * 2.4
    
    waist_width_px = hip_width_px * 0.85
    waist_cm = (waist_width_px / pixels_per_cm) * 2.2
    
    hip_circumference_cm = hip_width_cm * 2.3
    
    measurements = {
        "height": round(height_cm, 1),
        "shoulder_width": round(shoulder_width_cm, 1),
        "chest": round(chest_cm, 1),
        "waist": round(waist_cm, 1),
        "hip": round(hip_circumference_cm, 1),
        "torso_length": round(torso_length_cm, 1),
        "calibration_method": calibration_method
    }
    
    if any(np.isnan(v) or np.isinf(v) for k, v in measurements.items() if k != "calibration_method"):
        raise ValueError("Measurement calculation resulted in invalid values. Please try a clearer photo.")
    
    return measurements

def get_size_recommendation(measurements: Dict) -> Dict:
    chest = measurements["chest"]
    waist = measurements["waist"]
    hip = measurements["hip"]
    
    size_chart = {
        "XS": {"chest": (76, 86), "waist": (61, 71), "hip": (84, 94)},
        "S": {"chest": (86, 96), "waist": (71, 81), "hip": (94, 104)},
        "M": {"chest": (96, 106), "waist": (81, 91), "hip": (104, 114)},
        "L": {"chest": (106, 116), "waist": (91, 101), "hip": (114, 124)},
        "XL": {"chest": (116, 126), "waist": (101, 111), "hip": (124, 134)},
        "XXL": {"chest": (126, 140), "waist": (111, 125), "hip": (134, 148)}
    }
    
    best_size = None
    best_score = float('inf')
    
    for size, ranges in size_chart.items():
        chest_fit = chest >= ranges["chest"][0] and chest <= ranges["chest"][1]
        waist_fit = waist >= ranges["waist"][0] and waist <= ranges["waist"][1]
        hip_fit = hip >= ranges["hip"][0] and hip <= ranges["hip"][1]
        
        chest_diff = min(abs(chest - ranges["chest"][0]), abs(chest - ranges["chest"][1]))
        waist_diff = min(abs(waist - ranges["waist"][0]), abs(waist - ranges["waist"][1]))
        hip_diff = min(abs(hip - ranges["hip"][0]), abs(hip - ranges["hip"][1]))
        
        score = chest_diff + waist_diff + hip_diff
        
        if chest_fit and waist_fit and hip_fit:
            if score < best_score:
                best_score = score
                best_size = size
    
    if not best_size:
        for size, ranges in size_chart.items():
            chest_diff = min(abs(chest - ranges["chest"][0]), abs(chest - ranges["chest"][1]))
            waist_diff = min(abs(waist - ranges["waist"][0]), abs(waist - ranges["waist"][1]))
            hip_diff = min(abs(hip - ranges["hip"][0]), abs(hip - ranges["hip"][1]))
            
            score = chest_diff + waist_diff + hip_diff
            
            if score < best_score:
                best_score = score
                best_size = size
    
    return {
        "recommended_size": best_size,
        "size_chart": size_chart,
        "fit_notes": f"Based on chest: {chest}cm, waist: {waist}cm, hip: {hip}cm"
    }

@app.get("/")
async def root():
    return {"message": "Virtual Fitting Room API", "status": "running"}

@app.post("/analyze")
async def analyze_image(file: UploadFile = File(...)):
    try:
        contents = await file.read()
        
        image = Image.open(io.BytesIO(contents))
        image = image.convert('RGB')
        image_np = np.array(image)
        
        image_rgb = cv2.cvtColor(image_np, cv2.COLOR_RGB2BGR)
        
        results = pose.process(cv2.cvtColor(image_rgb, cv2.COLOR_BGR2RGB))
        
        if not results.pose_landmarks:
            raise HTTPException(status_code=400, detail="No person detected in image. Please upload a clear full-body photo.")
        
        height, width = image_np.shape[:2]
        
        measurements = calculate_measurements(results.pose_landmarks.landmark, width, height)
        
        size_recommendation = get_size_recommendation(measurements)
        
        landmarks_list = []
        for landmark in results.pose_landmarks.landmark:
            landmarks_list.append({
                "x": float(landmark.x),
                "y": float(landmark.y),
                "z": float(landmark.z),
                "visibility": float(landmark.visibility)
            })
        
        return {
            "success": True,
            "measurements": measurements,
            "size_recommendation": size_recommendation,
            "landmarks": landmarks_list
        }
    
    except HTTPException as he:
        raise he
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        print(f"Error processing image: {str(e)}")
        print(traceback.format_exc())
        raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
