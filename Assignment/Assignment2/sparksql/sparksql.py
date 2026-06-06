#!/usr/bin/env python
from pyspark import SparkContext
from pyspark.sql import SQLContext
from pyspark.sql.types import StructType, StructField, IntegerType, FloatType

sc = SparkContext(appName = 'AS2_DADS6002_SPARKSQL')
sql_con = SQLContext(sc)

input_file = sc.textFile('/user/cloudera/input/income.txt')

key_val_map = input_file.map(lambda x: x.split(","))
col_lst = key_val_map.map(lambda x: [int(x[0]), int(x[1]), float(x[2])])

schema = StructType([
	StructField('person_id', IntegerType(), True),
        StructField('district_id', IntegerType(), True),
        StructField('person_income', FloatType(), True)
])

df = sql_con.createDataFrame(col_lst, schema)

df.registerTempTable("person_data")

query = """
	SELECT district_id, AVG(person_income) AS avg_income
	FROM person_data
	GROUP BY district_id
	ORDER BY district_id
"""

df2 = sql_con.sql(query)

df2.show()

df2_rdd = df2.rdd.map(lambda x: str(x[0]) + "," + str(x[1]))

df2_rdd.coalesce(1).saveAsTextFile('/user/cloudera/as2_output_sql')

sc.stop()

