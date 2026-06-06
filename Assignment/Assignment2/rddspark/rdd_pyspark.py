#!/usr/bin/env python
from pyspark import SparkContext

# create SparkContext
sc = SparkContext(appName = 'AS2_DADS6002')

# read input file
input_file = sc.textFile('/user/cloudera/input/income.txt')

#create key-value pair (district_id, (income,1))
key_val_map = input_file.map(lambda x: x.split(","))
rdd_group = key_val_map.map(lambda cols: (int(cols[1]), (float(cols[2]), 1)))

#sum and count by reduceByKey
sum_count_rdd = rdd_group.reduceByKey(lambda x, y: (x[0] + y[0], x[1] + y[1])).sortByKey()

# avg income
avg_income_byKey = sum_count_rdd.map(lambda x: (x[0], x[1][0] / x[1][1]))

# reduce partition
rdd = avg_income_byKey.coalesce(1)
rdd.saveAsTextFile('/user/cloudera/as2_output')

# stop SparkContext
sc.stop()

