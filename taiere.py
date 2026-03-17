import cv2

imagine = cv2.imread(r"C:\Users\Student\Documents\Mita Alexandra\images.jpg")
imagine[:100] = 255
imagine_noua = cv2.imwrite(r"C:\Users\Student\Documents\Mita Alexandra\images_taiat.jpg", imagine)

cv2.imshow('Imagine noua', imagine)
cv2.waitKey(0)
cv2.destroyAllWindows()