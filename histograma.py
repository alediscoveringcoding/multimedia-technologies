from matplotlib import pyplot as plt
import cv2

imagine = cv2.imread(r"C:\Users\Student\Documents\Mita Alexandra\images.jpg")
gri = cv2.cvtColor(imagine, cv2.COLOR_BGR2GRAY)
hist = cv2.calcHist([gri], [0], None, [256], [0, 256])

plt.figure('Histograma')
plt.title("Grayscale Histogram")
plt.xlabel("Valori")
plt.ylabel("Pixeli")
plt.plot(hist)
plt.xlim([0, 256])
plt.show()