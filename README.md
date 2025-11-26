# Data Visualization - Kaggle Datasets

Interactive data visualization web application for exploring Kaggle datasets with beautiful, interactive charts.

## 🌺 Iris Dataset Visualization

This project features a comprehensive interactive visualization dashboard for the classic Iris flower dataset, showcasing various data visualization techniques and best practices.

### Features

- **Interactive Web Dashboard**: Built with Flask and Plotly.js
- **Multiple Chart Types**: 
  - Scatter plots
  - Box plots and Violin plots
  - Correlation heatmaps
  - 3D visualizations
  - Radar charts
  - Ridge plots
  - Parallel coordinates
- **Real-time Filtering**: Filter by species using checkboxes
- **Responsive Design**: Works on desktop and mobile devices
- **Sticky Navigation**: Header stays visible while scrolling

### Dataset

The Iris dataset contains 150 samples of iris flowers with measurements for:
- Sepal Length (cm)
- Sepal Width (cm)
- Petal Length (cm)
- Petal Width (cm)
- Species (Iris-setosa, Iris-versicolor, Iris-virginica)

**Source**: [Iris Species Dataset on Kaggle](https://www.kaggle.com/datasets/uciml/iris)

### Installation

1. **Clone the repository**:
   ```bash
   git clone git@github.com:akholab/DataVisualizationKaggle.git
   cd DataVisualizationKaggle
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - Windows (PowerShell):
     ```bash
     .\venv\Scripts\Activate.ps1
     ```
   - Windows (CMD):
     ```bash
     venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Usage

1. **Navigate to the Iris dataset directory**:
   ```bash
   cd datasets/iris
   ```

2. **Run the Flask application**:
   ```bash
   python app.py
   ```

3. **Open your browser** and navigate to:
   ```
   http://127.0.0.1:5000
   ```

### Project Structure

```
DataVisualization/
├── datasets/
│   └── iris/
│       ├── app.py                 # Flask web application
│       ├── summarize_iris.py      # Dataset summary script
│       ├── Iris.csv               # Dataset file
│       ├── templates/
│       │   └── index.html         # Interactive dashboard
│       └── static/                 # Static files (if needed)
├── requirements.txt               # Python dependencies
├── .gitignore                     # Git ignore rules
└── README.md                      # This file
```

### Technologies Used

- **Backend**: Flask (Python web framework)
- **Data Processing**: Pandas, NumPy
- **Visualization**: Plotly.js, Plotly (Python)
- **Data Source**: Kaggle API

### API Endpoints

- `GET /` - Main visualization dashboard
- `GET /api/data` - Returns full dataset as JSON
- `GET /api/summary` - Returns dataset statistics
- `GET /api/features` - Returns feature names

### Future Datasets

This project is designed to support multiple datasets. Future additions may include:
- Wine Quality Dataset
- Titanic Dataset
- And more...

### Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### License

This project is open source and available for educational purposes.

### Author

**akholab**

---

*Built with ❤️ for data visualization enthusiasts*

