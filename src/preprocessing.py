import pandas as pd
from utils.spark_session import get_spark

def load_locations_csv(path='data/delivery_locations.csv'):
    # returns pandas df and spark dataframe
    pdf = pd.read_csv(path)
    spark = get_spark()
    sdf = spark.createDataFrame(pdf)
    return pdf, sdf

if __name__ == '__main__':
    pdf, sdf = load_locations_csv()
    print('Pandas preview:')
    print(pdf.head())
