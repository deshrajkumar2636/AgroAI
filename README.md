Working Link: https://agroai-production-e492bdd6.up.railway.app/

AgroAI -- AI-Powered Plant Disease Detection
Empowering Farmers with AI for Smarter and Healthier Agriculture.

AgroAI is an AI-powered smart agriculture project that helps users
identify possible plant diseases from leaf images. It uses a
deep-learning image classification model based on MobileNetV2 to
analyze an uploaded leaf image and predict the most likely disease
class.

The project is designed to make AI-based crop health support easier to
access through a simple, farmer-friendly interface.
Key Features
- Leaf image analysis: Upload a plant-leaf image for disease
  prediction.
- Deep-learning model: Uses a MobileNetV2-based model for image
  classification.
- Prediction confidence: Displays the model's confidence score
  with the prediction.
- Visual explanation: Includes Grad-CAM visualization to help show
  which image regions influenced the model's prediction.
- Agricultural guidance: Provides disease-related information and
  suggested care or treatment recommendations.
- Bilingual interface: Supports English and Hindi.
- Image quality checks: Helps guide users toward clearer leaf
  images for analysis.
How It Works
1. Open AgroAI.
2. Upload a clear image of a plant leaf.
3. The application preprocesses the image into the format expected by
   the trained model.
4. The model analyzes the image and predicts the most likely class.
5. The application displays the prediction, confidence score, visual
   explanation (where available), and related guidance.
Technology Stack
- Programming language: Python
- Machine learning / deep learning: TensorFlow / Keras
- Model architecture: MobileNetV2
- Interface: Streamlit
- Model explainability: Grad-CAM
- Image processing: Python image-processing libraries
Project Structure
AgroAI/
├── config.py
├── app.py
├── models/
│   ├── predict.py
│   ├── train_model.py
│   ├── evaluate.py
│   ├── gradcam.py
│   └── artifacts/
├── utils/
│   ├── preprocessing.py
│   └── helpers/
├── services/
│   ├── advisory/
│   ├── recommendation/
│   └── chatbot_engine/
└── README.md
The structure above is a guide based on the project's described
modules. Update file and folder names to match the exact contents of
your repository.
Installation
1. Clone the repository:
   git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
   cd YOUR-REPOSITORY
2. Create and activate a virtual environment (recommended):
   python -m venv venv
   On Windows:
   venv\Scripts\activate
   On macOS / Linux:
   source venv/bin/activate
3. Install the required dependencies:
   pip install -r requirements.txt
4. Start the application (if the Streamlit entry file is app.py):
   streamlit run app.py
If your entry file or dependency file has a different name, adjust these
commands accordingly.
Model and Dataset
AgroAI uses a trained MobileNetV2-based image classification model.
Model performance depends on the quality, variety, and labeling of the
training data. The supported crops and disease classes are determined by
the dataset and the class labels used when training the model.

For best results, upload a clear image showing the affected leaf under
good lighting, preferably with a simple background.
Important Note
AgroAI is an educational and decision-support project. Its predictions
are model-generated estimates and should not be treated as a confirmed
agricultural diagnosis. For serious crop problems, users should consult
a qualified agricultural expert before applying pesticides or other
treatments.
Future Improvements
- Expand the range of supported crops and disease classes.
- Improve accuracy and reliability using diverse, high-quality
  datasets.
- Add more regional-language support.
- Enhance recommendations with location- and crop-specific
  information.
- Evaluate the model on real-world field images.
Contributing
Contributions, suggestions, and bug reports are welcome. Please open an
issue to discuss a proposed change before submitting a major update.
License
Add a license file before reusing or distributing this project. Until a
license is added, all rights remain with the repository owner.
