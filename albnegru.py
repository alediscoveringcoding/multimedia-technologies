import cv2

# citim imaginea
imagine = cv2.imread(r"C:\Users\Student\Documents\Mita Alexandra\images.jpg")

# convertim imaginea in gri folosind functia din cv2 - COLOR_BGR2GRAY
gri = cv2.cvtColor(imagine, cv2.COLOR_BGR2GRAY)

# afisam imaginea originala si cea convertita
cv2.imshow("Imagine originala", imagine)
cv2.imshow("Imagine convertita in gri", gri)

cv2.waitKey(0)
cv2.destroyAllWindows()