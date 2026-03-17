import cv2

imagine = cv2.imread(r"C:\Users\Student\Documents\Mita Alexandra\images.jpg")
cv2.imshow('Imagine', imagine[:, :, 1])
cv2.waitKey(0)
cv2.destroyAllWindows()