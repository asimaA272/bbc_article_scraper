import cv2
import os
import numpy as np
from sklearn.preprocessing import StandardScaler

# Folder jahan images hain
folder = "images"

features = []

# Loop through all files
for file in os.listdir(folder):
    if file.lower().endswith(".jpg"):
        path = os.path.join(folder, file)
        
        # Image read
        img = cv2.imread(path)
        
        # Resize to 128x128
        img = cv2.resize(img, (128,128))
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Flatten to 1D array
        feature = gray.flatten()
        features.append(feature)

# Convert to numpy array
features = np.array(features)

# Feature scaling
scaler = StandardScaler()
scaled_features = scaler.fit_transform(features)

print("Number of images processed:", len(features))
print("Feature shape:", scaled_features.shape)