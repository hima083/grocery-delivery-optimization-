from pyspark.sql import SparkSession

def get_spark(app_name='grocery_route_optimization', master='local[*]'):
    return SparkSession.builder             .appName(app_name)             .master(master)             .getOrCreate()
