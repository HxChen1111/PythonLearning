# ask user to enter weight value
# ask user to choose unit Lbs or Kg
#if input is L, convert pounds to kilos
#if input is K, convert kilos to pounds
#otherwise
#print error
weight = int(input("What is your weight? "))
type = input("(L)bs or (K)g ")
if type.upper() == "L" :
    print(f"You are {weight * 0.45} kilos")
elif type.upper() == "K" :
    print(f"You are {weight / 0.45} pounds")
else:
    print('error')