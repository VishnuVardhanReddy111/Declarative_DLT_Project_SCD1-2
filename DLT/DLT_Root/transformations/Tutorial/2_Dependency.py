# import dlt
# from pyspark.sql.functions import *

# # Creating and End to end pipeline

# # Staging Area

# @dlt.table( name='staging_orders')

# def staging_orders():
#     df = spark.readStream.table('datalakelessons.source.orders')
#     return df

# #Creating Transformed Area

# @dlt.view(name="orders_transformed")

# def orders_transformed():
#     df = dlt.readStream("staging_orders")
#     df = df.withColumn('status',lower(col('status')))
#     return df

# #Aggregated Area
# @dlt.table(name="orders_agg")

# def orders_agg():
#     df = dlt.readStream("orders_transformed")
#     df = df.groupBy('status').count()
#     return df
