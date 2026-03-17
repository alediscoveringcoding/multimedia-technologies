import cv2

imagine = cv2.imread(r"C:\Users\Student\Documents\Mita Alexandra\images.jpg")

imagine_opusa = cv2.bitwise_not(imagine)
cv2.imwrite(r"C:\Users\Student\Documents\Mita Alexandra\images_opus.jpg", imagine_opusa)

cv2.imshow('Imagine opusa', imagine_opusa)
cv2.waitKey(0)
cv2.destroyAllWindows()