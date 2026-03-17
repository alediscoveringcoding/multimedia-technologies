import cv2
import imutils

unghi = 15
imagine = cv2.imread(r"C:\Users\Student\Documents\Mita Alexandra\images.jpg")

imagine_rotita = imutils.rotate(imagine, unghi)
cv2.imwrite(r"C:\Users\Student\Documents\Mita Alexandra\images_rotire.jpg", imagine_rotita)

cv2.imshow("Imagine Rotita", imagine_rotita)
cv2.waitKey(0)
cv2.destroyAllWindows()