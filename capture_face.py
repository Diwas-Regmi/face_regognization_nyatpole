import cv2 ## importing opencv 
import time as t #importing time module 
import os

directory_path = "face_dataset"

user_name = input("Enter your name: ").strip().lower()

user_path = f"face_dataset/{user_name}"
if os.path.isdir(directory_path):
    print(f"The folder already exists")
    if os.path.isdir(user_path):
        pass
    else:
        os.makedirs(user_path, exist_ok=True)
else:
    print(f"The folder does not exists. Creating the folder.")
    os.makedirs(directory_path, exist_ok=True)
    os.makedirs(user_path, exist_ok=True)


# user_name = input("Enter your name: ").strip().lower()

# Opening the camera
print("Opening the webcam")
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Could not open video source.")
    exit()
print("Camera successfully opened")
ret, frame = cap.read()
for count in range(500):
    ret, frame = cap.read()
    
    if not ret:
        print("Failed to capture image")
        break

    ### saving the image
    image_path = os.path.join(f"{directory_path}/{user_name}", f"{count}.jpg")

    cv2.imwrite(image_path, frame)

    ## Showing image 
    cv2.imshow("Capturing images",frame)


    print(f"Image {count} saved!")
    t.sleep(0.1)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print(f"Image captured completed for user: {user_name}")
    