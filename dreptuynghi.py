import cv2

imagine = cv2.imread(r"C:\Users\Student\Documents\Mita Alexandra\images.jpg")
start = (50, 50)
stop = (220, 150)
culoare = (0, 0, 255)
grosime = 3

imagine_noua = cv2.rectangle(imagine, start, stop, culoare, grosime)
cv2.imwrite(r"C:\Users\Student\Documents\Mita Alexandra\images_dreptunghi.jpg", imagine_noua)

cv2.imshow('Imagine cu dreptunghi', imagine_noua)
cv2.waitKey(0)
cv2.destroyAllWindows()