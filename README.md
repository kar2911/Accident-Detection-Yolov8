# 🚗 Accident Detection Model

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![YOLOv8](https://img.shields.io/badge/YOLOv8-Latest-green.svg)](https://ultralytics.com/yolov8)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-red.svg)](https://opencv.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

An advanced accident detection system built using YOLOv8, capable of detecting vehicle accidents in real-time through live camera feeds, images, or videos. This deep learning model is trained on a comprehensive dataset of 3200+ annotated images to ensure high accuracy and reliability.

## 🎯 Project Overview

This project addresses the critical problem of road accident detection using state-of-the-art computer vision and deep learning techniques. The model can automatically identify accidents and alert relevant authorities, potentially saving lives through faster emergency response times.



## 🔍 Problem Statement

Road accidents pose a significant threat to public safety, particularly in India:

- **4.5 lakh** road accidents occurred in India in 2019
- **1.5 lakh+** fatalities resulted from these accidents
- **67%** of accident victims are between ages 18-45
- Delayed emergency response increases casualty rates

## 🚀 Key Features

- **Real-time Detection**: Process live camera feeds for immediate accident detection
- **Multi-format Support**: Works with images, videos, and live streams
- **High Accuracy**: Trained on 3200+ diverse accident scenarios
- **Fast Processing**: Optimized for quick response times
- **Scalable Architecture**: Easy integration with existing traffic management systems

## 🛠️ Technology Stack

- **Deep Learning Framework**: YOLOv8 (You Only Look Once v8)
- **Development Environment**: Google Colab with GPU acceleration
- **Programming Language**: Python 3.8+
- **Computer Vision**: OpenCV
- **Data Annotation**: Roboflow
- **Machine Learning Libraries**: Ultralytics, PyTorch

## 📊 Model Performance

### Training Metrics
- **Dataset Size**: 3200+ annotated images
- **Training Epochs**: 25 iterations
- **Data Split**: Train (80%) | Validation (10%) | Test (10%)
- **Image Resolution**: 640x640 pixels
- **Model Variant**: YOLOv8s (Small)

## 🔧 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- CUDA-compatible GPU (recommended)
- Google Colab account (for cloud training)

### Installation Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/Accident-Detection-Model.git
   cd Accident-Detection-Model
   ```

2. **Install YOLOv8**
   ```bash
   pip install ultralytics==8.0.20
   ```

3. **Install additional dependencies**
   ```bash
   pip install opencv-python
   pip install matplotlib
   pip install numpy
   ```

4. **For Google Colab users**
   ```python
   # Mount Google Drive
   from google.colab import drive
   drive.mount('/content/drive')
   
   # Verify GPU availability
   !nvidia-smi
   ```

## 🎯 Usage

### Training the Model
```bash
# Navigate to project directory
%cd /content/drive/MyDrive/Accident Detection model

# Start training
!yolo task=detect mode=train model=yolov8s.pt data=data.yaml epochs=25 imgsz=640 plots=True
```

### Model Validation
```bash
# Validate trained model
!yolo task=detect mode=val model=runs/detect/train/weights/best.pt data=data.yaml
```

### Making Predictions

#### On Test Images
```bash
!yolo task=detect mode=predict model=runs/detect/train/weights/best.pt conf=0.25 source=data/test/images
```

#### On Custom Image/Video
```bash
!yolo task=detect mode=predict model=runs/detect/train/weights/best.pt source="path/to/your/file.jpg" save=true
```

Results will be saved in the `runs/detect/predict` folder.

## 📁 Project Structure

```
Accident-Detection-Model/
├── data/
│   ├── train/
│   ├── val/
│   ├── test/
│   └── data.yaml
├── runs/
│   └── detect/
│       ├── train/
│       └── predict/
├── models/
├── utils/
├── README.md
└── requirements.txt
```

## 🔄 Data Pipeline

### 1. Data Collection
- **Sources**: YouTube videos, Google Images, Kaggle datasets
- **Volume**: 3200+ diverse accident scenarios
- **Quality**: High-resolution images with varied conditions

### 2. Data Annotation
- **Platform**: Roboflow annotation tool
- **Process**: Manual bounding box annotation for accident regions
- **Null Handling**: Images without accidents marked as NULL
- **Export Format**: YOLOv8 compatible format

### 3. Data Preprocessing
- **Augmentation**: Automatic augmentation through Roboflow
- **Normalization**: Pixel value normalization
- **Resizing**: Standardized to 640x640 resolution

## 🎯 Applications & Use Cases

### Current Applications
- Highway surveillance systems
- Traffic management centers
- Insurance claim verification
- Research and development

### Future Potential
- **Smart City Integration**: Connect with traffic light systems
- **Emergency Services**: Automatic ambulance dispatch
- **Insurance**: Automated claim processing
- **Mobile Apps**: Personal safety applications

## 🔬 Research Background

### Literature Review
- **Sreyan Ghosh (2019)**: CNN-based video frame classification
- **Deeksha Gour (2019)**: Computer vision and neural networks approach

### Research Contributions
- **Enhanced Dataset**: 3200+ images vs. limited previous datasets
- **Latest Technology**: YOLOv8 vs. older YOLO versions
- **Real-world Focus**: Practical deployment considerations
- **Performance Optimization**: GPU acceleration and cloud computing

## 🚧 Challenges & Solutions

| Challenge | Solution |
|-----------|----------|
| Result saving in YOLOv8 | Added `save=true` parameter in prediction commands |
| Null image annotation | Used Roboflow's built-in NULL marking feature |
| Optimal epochs determination | Research-based selection of 150-200 epochs |
| Model variant selection | Chose YOLOv8s for balance of speed and accuracy |

## 📈 Future Improvements

### Short-term Goals
- [ ] Add "No Accident" classification label
- [ ] Expand dataset to 5000+ images
- [ ] Include more accident types (car-truck, multi-vehicle, etc.)
- [ ] Implement real-time alerts system

### Long-term Vision
- [ ] Deploy as web application using Flask
- [ ] Integrate with IoT devices for smart traffic management
- [ ] Develop mobile application
- [ ] Compare with other ML models (SSD, R-CNN)
- [ ] Add severity assessment capabilities

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

### How to Contribute
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Authors

- **Your Name** - *Initial work* - [@yourusername](https://github.com/yourusername)

## 🙏 Acknowledgments

- Ultralytics team for YOLOv8 framework
- Roboflow for annotation platform
- Google Colab for computational resources
- Open source community for various tools and libraries

## 📞 Contact

- **Email**: your.email@example.com
- **LinkedIn**: [Your LinkedIn](https://linkedin.com/in/yourprofile)
- **Project Link**: [https://github.com/yourusername/Accident-Detection-Model](https://github.com/yourusername/Accident-Detection-Model)

---

<div align="center">
  <strong>⭐ Star this repository if you found it helpful! ⭐</strong>
</div>

---

*Made with ❤️ for safer roads and communities*
