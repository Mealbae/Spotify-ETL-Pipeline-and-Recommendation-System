import pandas as pd
import kaggle
import os
import logging
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError
from dotenv import load_dotenv

# Set up professional logging instead of basic print statements
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Load the passwords from your .env file
load_dotenv()

def extract_data() -> pd.DataFrame:
    """Downloads dataset from Kaggle and loads it into a Pandas DataFrame."""
    logging.info("Starting Extraction phase...")
    try:
        # This uses your new kaggle.json file automatically!
        kaggle.api.dataset_download_files('maharshipandya/-spotify-tracks-dataset', path='.', unzip=True)
        df = pd.read_csv('dataset.csv')
        logging.info(f"Successfully extracted {len(df)} rows.")
        return df
    except Exception as e:
        logging.error(f"Extraction failed: {e}")
        raise

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    """Cleans and formats the raw Spotify data."""
    logging.info("Starting Transformation phase...")
    try:
        # Drop the useless index column if it exists
        if 'Unnamed: 0' in df.columns:
            df = df.drop(columns=['Unnamed: 0'])
            
        # Clean up the data
        initial_count = len(df)
        df = df.drop_duplicates(subset=['track_id'])
        df = df.dropna(subset=['track_name', 'artists'])
        logging.info(f"Dropped {initial_count - len(df)} bad/duplicate rows.")

        # Feature Engineering: Convert milliseconds to minutes
        df['duration_mins'] = round(df['duration_ms'] / 60000, 2)
        df = df.drop(columns=['duration_ms'])
        
        # Standardize text for better querying later
        df['track_genre'] = df['track_genre'].astype(str).str.lower().str.strip()

        logging.info(f"Transformation complete. {len(df)} rows ready.")
        return df
    except Exception as e:
        logging.error(f"Transformation failed: {e}")
        raise

def load_data(df: pd.DataFrame):
    """Pushes the cleaned DataFrame to your local MySQL database."""
    logging.info("Starting Load phase...")
    
    # Pulling credentials securely from the hidden .env file
    user = os.getenv('DB_USER')
    password = os.getenv('DB_PASSWORD')
    host = os.getenv('DB_HOST')
    port = os.getenv('DB_PORT')
    db = os.getenv('DB_NAME')

    connection_string = f"mysql+pymysql://{user}:{password}@{host}:{port}/{db}"
    
    try:
        engine = create_engine(connection_string)
        # We use chunksize so we don't overwhelm your computer's memory
        df.to_sql(name='tracks', con=engine, if_exists='replace', index=False, chunksize=10000)
        logging.info("SUCCESS! Data loaded to MySQL.")
    except SQLAlchemyError as e:
        logging.error(f"Database connection or load failed. Check your .env file! MySQL Error: {e}")
        raise

# This is where the script actually starts running
if __name__ == "__main__":
    try:
        raw_df = extract_data()
        clean_df = transform_data(raw_df)
        load_data(clean_df)
    except Exception as e:
        # If it fails, this line will now print exactly why it failed
        logging.critical(f"Pipeline failed. Error: {e}")