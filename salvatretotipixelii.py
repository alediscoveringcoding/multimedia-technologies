import cv2

imagine = cv2.imread(r"C:\Users\Student\Documents\Mita Alexandra\images.jpg", 0)
rows, cols = imagine.shape
f = open(r"C:\Users\Student\Documents\Mita Alexandra\fisier.txt", "w")
for i in range(rows):
    for j in range(cols):
        k = imagine[i, j]
        f.write("%d\n" % k)
f.close()