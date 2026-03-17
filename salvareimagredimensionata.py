import cv2

imagine = cv2.imread(r"C:\Users\Student\Documents\Mita Alexandra\images.jpg")
scale_percent = 30

width = int(imagine.shape[1] * scale_percent / 100)
height = int(imagine.shape[0] * scale_percent / 100)
dim = (width, height)

resized = cv2.resize(imagine, dim, interpolation=cv2.INTER_AREA)

cv2.imwrite(r"C:\Users\Student\Documents\Mita Alexandra\images_redimensionat.jpg", resized)

print('Dimensiune veche : ', imagine.shape)
print('Dimensiune noua : ', resized.shape)

cv2.imshow('Imagine veche', imagine)
cv2.imshow('Imagine redimensionata', resized)
cv2.waitKey(0)
cv2.destroyAllWindows()