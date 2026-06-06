#!/usr/bin/env python

from __future__ import division
import sys

cur_dis = None
total = 0
count = 0

for line in sys.stdin:
	district, income = line.strip().split('\t', 1)
	income = float(income)

	if cur_dis != district:
		if cur_dis:
			print '%s\t%s' % (cur_dis, total/count)

		total = income
		count = 1
		cur_dis = district
	
	else:
		total += income
		count += 1

if cur_dis:
	print '%s\t%s' % (cur_dis, total/count)
		
