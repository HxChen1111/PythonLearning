#逻辑运算符
#If applicant has high income AND good credit
#Eligible for load
has_high_income = True
has_good_credit = False
if has_high_income and has_good_credit: #and:both
    print("Eligible for load")
else:
    print("Not eligible for load")

#If applicant has high income OR good credit
#Eligible for load
if has_high_income or has_good_credit: #or:at least one
    print("Eligible for load")
else:
    print("Not eligible for load")

#If applicant has high income AND NOT criminal record
#Eligible for load
criminal_record = False
if has_high_income and not criminal_record:
    print("Eligible for load")
else:
    print("Not eligible for load")