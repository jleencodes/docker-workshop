import pandas as pd
from sqlalchemy import create_engine
from tqdm.auto import tqdm  #allow yyou to view progress of chunks loaded 

# need to specify the types
dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}

parse_dates = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime"
]

def run ():
    pg_user = 'root'
    pg_pass = 'root'
    pg_host = 'localhost'
    pg_port = 5432
    pg_db = 'ny_taxi'

    year= 2021
    month = 1
    chunksize = 100000
    target_table = 'yellow_taxi_data'

    #this is the prefix link so we can alter the desired data later 
    prefix = 'https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow'

    # variable that holds the full url once it's put together
    url = f'{prefix}/yellow_tripdata_{year}-{month:02d}.csv.gz' 
    
    #now you want to create your engine 
    engine = create_engine(f'postgresql://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}')

    # we are setting df_iter which is not a dataframe but instead an iterator object
    df_iter = pd.read_csv(
        url,
        #we previously saved the data type types inside dtype
        dtype=dtype,
        # tells which columns should be treated as dates
        parse_dates=parse_dates,
        #enables streaming the file chunk by chunk
        iterator=True, 
        # sets the chunk size 
        chunksize=chunksize,
    )

    #sets boolean to true so table is only creates at the beginning 
    first = True

    # loads the chunks of the dataframes onto postgres table
    for df_chunk in tqdm(df_iter):
        if first:
            # creates the table you will be inserting data to 
            df_chunk.head(0).to_sql(
                name=target_table, 
                con=engine, 
                if_exists='replace'
            )
                # changes boolean to false once the table is created 
            first = False
        #inserts data 
        df_chunk.to_sql(name=target_table, con=engine, if_exists='append')
    
if __name__ == '__main__':
    run()

