Surface Crack Detection using Deep Learning

Overview
Surface crack detection is an important task in structural health monitoring for infrastructure such as bridges, buildings, and roads. Manual inspection is time-consuming and prone to human error.
This project uses **Deep Learning techniques (CNN and ResNet)** to automatically detect cracks in surface images.

The system analyzes input images and classifies them as **Crack** or **No Crack**, helping improve inspection efficiency and safety.

Objectives
* Detect cracks in surface images using deep learning models.
* Compare the performance of **CNN, ResNet, and Hybrid models**.
* Build an easy-to-use prediction interface.
* Improve infrastructure monitoring using AI.

Technologies Used
* Python
* TensorFlow / Keras
* Convolutional Neural Networks (CNN)
* ResNet Architecture
* NumPy
* Matplotlib

Project Structure
cnn.ipynb – CNN model implementation
cnn_train.ipynb – Training the CNN model
resnet.ipynb – ResNet model implementation
hybrid.ipynb – Hybrid deep learning model
main.py – Main execution file
style.css – UI styling
training_hist.json – Training history data
cnn_model.keras – Saved trained model

How the Model Works
1. The dataset contains images of cracked and non-cracked surfaces.
2. Images are preprocessed and resized.
3. Deep learning models are trained to learn crack patterns.
4. The trained model predicts whether a new image contains a crack.

Results
The trained models successfully detect cracks from surface images with good accuracy.
Among the tested models, **ResNet showed better performance compared to basic CNN models**.

Future Improvements
* Improve accuracy using larger datasets.
* Deploy the model as a web application.
* Integrate real-time crack detection for infrastructure monitoring.

Author
Geethika Bestha
Vellore Institute of Technology
