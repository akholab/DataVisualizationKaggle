from flask import Flask, render_template, jsonify
import pandas as pd
import os

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

app = Flask(__name__, 
            template_folder=os.path.join(script_dir, 'templates'),
            static_folder=os.path.join(script_dir, 'static'))

# Load the dataset
file_path = os.path.join(script_dir, 'Iris.csv')
df = pd.read_csv(file_path)

@app.route('/')
def index():
    """Main visualization page"""
    return render_template('index.html')

@app.route('/api/data')
def get_data():
    """API endpoint to get the full dataset"""
    return jsonify(df.to_dict(orient='records'))

@app.route('/api/summary')
def get_summary():
    """API endpoint to get dataset summary statistics"""
    features = ['SepalLengthCm', 'SepalWidthCm', 'PetalLengthCm', 'PetalWidthCm']
    summary = {
        'shape': {'rows': len(df), 'columns': len(df.columns)},
        'features': features,
        'species': df['Species'].unique().tolist(),
        'species_counts': df['Species'].value_counts().to_dict(),
        'statistics': df[features].describe().to_dict(),
        'correlation': df[features].corr().to_dict()
    }
    return jsonify(summary)

@app.route('/api/features')
def get_features():
    """API endpoint to get feature names"""
    features = ['SepalLengthCm', 'SepalWidthCm', 'PetalLengthCm', 'PetalWidthCm']
    return jsonify(features)

if __name__ == '__main__':
    print("🌺 Starting Iris Dataset Visualization Server...")
    print(f"📊 Dataset: {len(df)} rows, {len(df.columns)} columns")
    print("🌐 Open your browser and navigate to: http://127.0.0.1:5000")
    print("Press CTRL+C to stop the server")
    app.run(debug=True, host='127.0.0.1', port=5000)

