import cv2

imagine = cv2.imread(r"C:\Users\Student\Documents\Mita Alexandra\images.jpg")

c_imagine = imagine.copy()
masca = imagine[:, :, 0] < 30
c_imagine[masca] = [100, 0, 0]

cv2.imwrite(r"C:\Users\Student\Documents\Mita Alexandra\images_masca_albastra.jpg", c_imagine)

cv2.imshow('Imagine RGB', c_imagine)
cv2.waitKey(0)
cv2.destroyAllWindows()