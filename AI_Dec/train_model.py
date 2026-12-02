import tensorflow as tf
from keras import layers, models, applications

# 1. โหลดข้อมูลแบบรวดเร็ว
train_ds = tf.keras.utils.image_dataset_from_directory(r"C:\Users\Pirac\OneDrive\Desktop\ManageData\FaceDB", image_size=(224, 224), batch_size=32)
val_ds = tf.keras.utils.image_dataset_from_directory(r"C:\Users\Pirac\OneDrive\Desktop\ManageData\Check", image_size=(224, 224), batch_size=32)

# 2. ใช้ Transfer Learning (MobileNetV2 เร็วและแม่นยำ)
base_model = applications.MobileNetV2(input_shape=(224, 224, 3), include_top=False, weights='imagenet')
base_model.trainable = False # ล็อกน้ำหนักโมเดลเดิมไว้

model = models.Sequential([
    layers.Rescaling(1./255, input_shape=(224, 224, 3)),
    base_model,
    layers.GlobalAveragePooling2D(),
    layers.Dense(128, activation='relu'),
    layers.Dense(len(train_ds.class_names), activation='softmax')
])

# 3. Compile และ Train
model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])
model.fit(train_ds, validation_data=val_ds, epochs=10)

# 4. เซฟโมเดล
model.save('model_v2.h5')
print("เทรนเสร็จสิ้น! บันทึกเป็น model_v2.h5 เรียบร้อย")