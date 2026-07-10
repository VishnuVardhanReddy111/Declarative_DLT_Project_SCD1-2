# import dlt

# ##Creating Streaming Table

# @dlt.table(name = "first_streaming_table")
# def first_streaming_table():
#     df =  spark.readStream.table('datalakelessons.source.orders')
#     return df


# #Creating Materialized View

# @dlt.table(name = "first_mat_view")
# def first_mat_view():
#     df = dlt.read("datalakelessons.source.orders")
#     return df

# #Batch View

# @dlt.view(name = "first_batch_view")
# def first_batch_view():
#     df = dlt.read("datalakelessons.source.orders")
#     return df

# #Create Streaming View
# @dlt.view()
# def First_Stream_View():
#     df = spark.readStream.table('datalakelessons.source.orders')
#     return df
