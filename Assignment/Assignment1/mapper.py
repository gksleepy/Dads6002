#!/usr/bin/env python

import sys

#Input comes from STDIN (standard input)
for line in sys.stdin:
	# Remove leading and trailing whitespace and split with,
	line = line.strip().split(',')
	# Check if the line has all three parts
	if len(line) == 3:
		personal_id = line[0]
		district_id = line[1]
		personal_income = line[2]
		# Emit district_id as the key and personal_income as the value
		print '%s\t%s' % (district_id, personal_income)
