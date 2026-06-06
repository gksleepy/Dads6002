import random
f = open("income.txt","w")

for i in range(500):
	person_id = random.randint(10000, 99999)
	district_id = random.randint(1, 5)
	income = random.randint(10000, 300000)
	
	f.write("%s,%s,%s\n" % (
		person_id,
		district_id,
		income
	))
f.close()
print("Done")
