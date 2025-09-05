import cv2
import numpy as np
import os

img = np.zeros((500, 500, 3),dtype="uint8")

cv2.circle(img,(250, 250),100,(155, 0, 0), -1)

cv2.rectangle(img, (50,50), (200,200), (0,255,0), 3)

cv2.line(img, (0,0), (500, 500), (0, 0, 255), 5)

filename = "dibujo.jpg"
cv2.imwrite(filename, img)

print(f"Imagen guardada como {filename}")

os.system(f"explorer.exe {filename}")
