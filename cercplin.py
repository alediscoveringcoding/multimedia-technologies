import cv2

imagine = cv2.imread(r"C:\Users\Student\Documents\Mita Alexandra\images.jpg")
centrul_cercului = (100, 100)
raza = 50
culoare = (0, 255, 0)
grosime = -1

imagine_noua = cv2.circle(imagine, centrul_cercului, raza, culoare, grosime)
cv2.imwrite(r"C:\Users\Student\Documents\Mita Alexandra\images_cerc_plin.jpg", imagine_noua)

cv2.imshow('Imagine cu cerc plin', imagine_noua)
cv2.waitKey(0)
cv2.destroyAllWindows()