#if的使用方式
#Price of a house is $1M.
#If buyer has good credit, they need to put down 10%
#Otherwise
#they need to put down 20%
#Print the down payment

Price = 1

good_credit = True


if good_credit:
    print(f"The down payment is ${Price * 0.1}M")
else:
    print('The down payment is $' +  str(Price*0.2) + ' M')

good_credit = False

if good_credit:
    down_payment = Price * 0.1
else:
    down_payment = Price * 0.2

print(f"The down payment is ${down_payment}M")