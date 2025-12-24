# 🎬 Movie Recommendation System

## 📌 Project Description
This project is a **Movie Recommendation System** that suggests movies to users based on:
- Their previous ratings
- Similar users’ preferences
- Movie content such as genres
- Sentiment analysis concepts (future extension)

The system uses **Machine Learning techniques** like collaborative filtering and content-based filtering to provide personalized movie recommendations.

---

## 🚀 Features
- User-Based Collaborative Filtering
- Content-Based Movie Recommendation
- Hybrid Recommendation System
- Uses real-world movie datasets
- Easy to run and understand

---

## 📊 Dataset Used
- MovieLens Dataset  
  - `movies.csv` → Movie details (title, genres)
  - `ratings.csv` → User ratings for movies

Dataset Source:
- Kaggle – MovieLens Dataset

---

## 🛠️ Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- TextBlob
- Matplotlib
- VS Code

---

## ▶️ How to Run the Project (Windows)

### Step 1: Clone or Download the Project


git clone <your-github-repo-link>


OR download ZIP and extract.

---

### Step 2: Create Virtual Environment


python -m venv venv
venv\Scripts\activate


---

### Step 3: Install Required Libraries


pip install -r requirements.txt


---

### Step 4: Run the Project


python main.py


---

## 🧪 Sample Output


User-Based Recommendation:
['Toy Story (1995)', 'Jumanji (1995)', 'Heat (1995)']

Content-Based Recommendation:
['A Bug's Life (1998)', 'Monsters, Inc. (2001)']

Hybrid Recommendation:
['Toy Story (1995)', 'A Bug's Life (1998)', 'Jumanji (1995)']


---

## 🔮 Future Improvements
- Add movie posters using TMDb API
- Implement deep learning recommendation models
- Improve sentiment analysis using real user reviews
- Build a web interface using Flask or Streamlit

---

## 👨‍💻 Author
Vishal Dubey – Movie Recommendation System
