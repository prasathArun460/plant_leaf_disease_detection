import os
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# 1. Configuration variables
# Change this to point toward your actual dataset directory structure:
# dataset/
#  ├── train/
#  │    ├── apple_scab/
#  │    ├── tomato_blight/
#  ├── validation/
#       ├── apple_scab/
#       ├── tomato_blight/
BASE_DIR = 'dataset/'
TRAIN_DIR = os.path.join(BASE_DIR, 'train')
VALIDATION_DIR = os.path.join(BASE_DIR, 'validation')

IMG_WIDTH, IMG_HEIGHT = 224, 224
BATCH_SIZE = 32
EPOCHS = 10
# Set NUM_CLASSES to the number of disease folders you have
NUM_CLASSES = 2 

# 2. Data Preprocessing & Augmentation
# This loads images in batches and slightly alters them to prevent overfitting
train_datagen = ImageDataGenerator(
    rescale=1.0/255.0,
    rotation_range=20,
    width_shift_range=0.2,
    height_shift_range=0.2,
    horizontal_flip=True,
    fill_mode='nearest'
)

# For validation data, we only rescale pixels
val_datagen = ImageDataGenerator(rescale=1.0/255.0)

try:
    train_generator = train_datagen.flow_from_directory(
        TRAIN_DIR,
        target_size=(IMG_WIDTH, IMG_HEIGHT),
        batch_size=BATCH_SIZE,
        class_mode='categorical'
    )

    validation_generator = val_datagen.flow_from_directory(
        VALIDATION_DIR,
        target_size=(IMG_WIDTH, IMG_HEIGHT),
        batch_size=BATCH_SIZE,
        class_mode='categorical'
    )
except FileNotFoundError as e:
    print("\n[!] Error: Dataset directory not found.")
    print("Please create a 'dataset/train' and 'dataset/validation' folder in your workspace containing your plant images.\n")
    exit()

# 3. Create the CNN Model
model = Sequential([
    # Convolutional Block 1
    Conv2D(32, (3, 3), activation='relu', input_shape=(IMG_WIDTH, IMG_HEIGHT, 3)),
    MaxPooling2D(pool_size=(2, 2)),
    
    # Convolutional Block 2
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D(pool_size=(2, 2)),
    
    # Convolutional Block 3
    Conv2D(128, (3, 3), activation='relu'),
    MaxPooling2D(pool_size=(2, 2)),
    
    # Fully Connected Layer
    Flatten(),
    Dense(512, activation='relu'),
    Dropout(0.5), # Helps prevent overfitting
    Dense(NUM_CLASSES, activation='softmax') # Softmax outputs the probability per class
])

# 4. Compile the Model
model.compile(
    optimizer='adam',
    loss='categorical_crossentropy',
    metrics=['accuracy']
)

# Show a summary of the CNN Architecture
model.summary()

# 5. Train the Model
print("\n[+] Starting CNN Training Process...")
history = model.fit(
    train_generator,
    steps_per_epoch=train_generator.samples // BATCH_SIZE,
    epochs=EPOCHS,
    validation_data=validation_generator,
    validation_steps=validation_generator.samples // BATCH_SIZE
)

# 6. Save the High-Level Model
MODEL_OUTPUT_NAME = 'plant_disease_model.h5'
model.save(MODEL_OUTPUT_NAME)
print(f"\n[+] Training Complete! Model saved successfully as '{MODEL_OUTPUT_NAME}'")
print("You can now uncomment the 'load_model' lines in app.py to use this locally!")
