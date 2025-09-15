BMI Calculator (Streamlit App)
A simple Body Mass Index (BMI) Calculator built with Streamlit.
This app allows users to input their weight and height, then calculates their BMI and provides health status feedback (Underweight, Normal, Overweight, or Obese).
 Features
•	Input weight in Kilograms (KG)
•	Input height in Metres (m)
•	Calculates BMI automatically
•	Provides instant feedback on weight status
•	User-friendly interface powered by Streamlit
 Installation & Setup
1. Clone the repository:
git clone https://github.com/your-username/bmi-calculator.git
cd bmi-calculator
2. Create and activate a virtual environment (optional but recommended):
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
3. Install dependencies:
pip install -r requirements.txt
4. Run the app:
streamlit run app.py
 Screenshot
<img width="886" height="451" alt="image" src="https://github.com/user-attachments/assets/47e96a72-89f6-45bc-a1ec-ab946849eb7e" />

📖 How It Works
1.	Enter your weight (KG).
2.	Enter your height (m).
3.	Click 'Calculate BMI'.
4.	The app displays your calculated BMI and health category:
- Underweight (BMI < 18.5)
- Normal weight (18.5 – 24.9)
- Overweight (25 – 29.9)
- Obese (≥ 30)
⚙️ Requirements
Python 3.7+
Streamlit
Install Streamlit with:
pip install streamlit
💡 Example
Input:
- Weight = 70 KG
- Height = 1.75 m
Output:
- BMI = 22.86
- "You have a normal weight." ✅
📜 License
This project is licensed under the MIT License – feel free to use and modify it.
