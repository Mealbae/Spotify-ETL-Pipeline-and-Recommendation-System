# Spotify End-to-End Data Pipeline & Recommendation Engine

## 📌 Project Overview
This project is a complete, end-to-end Machine Learning and Data Engineering pipeline. It automatically extracts data from the Spotify Tracks dataset, transforms and cleans the features, loads it into a relational database, and utilizes a mathematical model to recommend songs based on audio features.

## 🏗️ Architecture
1. **Extract:** Automated data ingestion via the Kaggle API.
2. **Transform:** Pandas-driven data cleaning (handling nulls, deduplication, feature engineering).
3. **Load:** SQLAlchemy integration to load structured data into a local **MySQL** database.
4. **Intelligence:** A Jupyter Notebook running a **Cosine Similarity** algorithm to recommend tracks based on scaled audio features (danceability, energy, tempo, etc.).

## 🚀 Tech Stack
* **Language:** Python 3
* **Data Engineering:** Pandas, SQLAlchemy, Kaggle API
* **Database:** MySQL
* **Machine Learning:** Scikit-Learn (MinMaxScaler, Cosine Similarity)
* **Environment:** Virtualenv, python-dotenv (for secret management)

## 🧠 The Machine Learning Model
Rather than relying on pre-built tags, this recommendation engine calculates the exact mathematical distance between songs using their raw audio features. It scales vectors like `tempo` and `valence` to find the nearest neighbors in a highly optimized vector space.