import dlt

#Expectations

customer_rules =  {
    "rule_1":"customer_id IS NOT NULL",
    "rule_2":"customer_name IS NOT NULL "
}




#Create Empty Streaming Table

@dlt.table(name="customers_stg")
@dlt.expect_all_or_drop(customer_rules)
def customers_stg():
    df = spark.readStream.table('datalakelessons.source.customers')
    return df