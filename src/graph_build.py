import math
from pyspark.sql import functions as F
from pyspark.sql.types import DoubleType
from utils.spark_session import get_spark

def haversine(lat1, lon1, lat2, lon2):
    # returns distance in kilometers
    R = 6371.0
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = math.sin(dphi/2.0)**2 + math.cos(phi1)*math.cos(phi2)*math.sin(dlambda/2.0)**2
    return 2*R*math.asin(math.sqrt(a))

def build_edge_distances(spark_df):
    # spark_df should have columns: location_id, latitude, longitude
    spark = get_spark()
    sdf = spark_df.alias('a').crossJoin(spark_df.alias('b'))             .filter(F.col('a.location_id') != F.col('b.location_id'))             .select(F.col('a.location_id').alias('src'),
                F.col('b.location_id').alias('dst'),
                F.col('a.latitude').alias('src_lat'),
                F.col('a.longitude').alias('src_lon'),
                F.col('b.latitude').alias('dst_lat'),
                F.col('b.longitude').alias('dst_lon'))
    # register a UDF
    hav_udf = F.udf(lambda la,lo,lb,lo2: float(haversine(la,lo,lb,lo2)), DoubleType())
    sdf2 = sdf.withColumn('distance_km', hav_udf('src_lat','src_lon','dst_lat','dst_lon'))
    return sdf2.select('src','dst','distance_km')

if __name__ == '__main__':
    from src.preprocessing import load_locations_csv
    _, sdf = load_locations_csv()
    edges = build_edge_distances(sdf)
    print('Sample edges:')
    edges.show(10, truncate=False)
