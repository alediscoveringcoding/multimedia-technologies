import cv2
import numpy as np

imagine = cv2.imread(r"C:\Users\Student\Documents\Mita Alexandra\images.jpg")
imagine = cv2.resize(imagine, (0, 0), None, .25, .25)

grey = cv2.cvtColor(imagine, cv2.COLOR_RGB2GRAY)
grey_3_channel = cv2.cvtColor(grey, cv2.COLOR_GRAY2BGR)

imagine_verticala = np.vstack((imagine, grey_3_channel))
imagine_orizontala = np.hstack((imagine, grey_3_channel))

cv2.imwrite(r"C:\Users\Student\Documents\Mita Alexandra\images_verticala.jpg", imagine_verticala)
cv2.imwrite(r"C:\Users\Student\Documents\Mita Alexandra\images_orizontala.jpg", imagine_orizontala)

cv2.imshow('Imagine initiala', imagine)
cv2.imshow('Imagine concatenata pe verticala', imagine_verticala)
cv2.imshow('Imagine concatenata pe orizontala', imagine_orizontala)
cv2.waitKey(0)
cv2.destroyAllWindows()