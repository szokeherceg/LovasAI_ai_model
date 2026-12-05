from ultralytics import YOLO

model = YOLO("horse_pose_015-4/weights/best.pt")
result = model("image.JPG")[0]

result.show()
result.save("result.png")