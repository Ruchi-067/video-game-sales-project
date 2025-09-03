from sqlalchemy import create_engine
import pandas as pd

def load_data_to_mysql(games_path, sales_path, root, password, host, database):
    # Create the connection string
    connection_string = f'mysql+mysqlconnector://{root}:{"ruchi17"}@{"localhost"}/{"video_game_analytics"}'
    engine = create_engine(connection_string)
    
    # Load data from CSV files
    games_df = pd.read_csv('C:\\Users\\ruchi\\OneDrive\\Desktop\\streamlit_app\\games.csv')
    sales_df = pd.read_csv('C:\\Users\\ruchi\\OneDrive\\Desktop\\streamlit_app\\vgsales.csv')
    
    # Load data into MySQL tables
    games_df.to_sql('games', con=engine, if_exists='replace', index=False)
    sales_df.to_sql('sales', con=engine, if_exists='replace', index=False)
    
    print("Data loaded successfully.")
