import dlt

sales_exp = {
    "rule_1":"sales_id IS NOT NULL"
}

#Empty streaming table
dlt.create_streaming_table(
    name="append_sales",
    expect_all_or_drop=sales_exp
)

#Creating East Sales flow
@dlt.append_flow(target="append_sales")
def east_sales():
    df = spark.readStream.table('datalakelessons.source.sales_east')
    return df

#Creating West Sales flow
@dlt.append_flow(target="append_sales")
def west_sales():
    df = spark.readStream.table('datalakelessons.source.sales_west')
    return df