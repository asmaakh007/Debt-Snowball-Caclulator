
print("***************The \"Debt Snowball\" Calculater*************")


debts=[] 

your_debts=input("do you have debts?(yes/no)")
while your_debts.lower()== "yes":

    debts_name=input("enter your debts name:")
    debts_amount=float(input("how much is your debts?")) 
    debts_info={"name":debts_name,"amount":debts_amount}
    debts.append(debts_info) 
    your_debts_check=input("do you want to add another debts?(yes/no)")
    if your_debts_check.lower()== "no":  
        break

def get_amount(cash):
    return cash["amount"] 

debts.sort(key=get_amount)
print(debts)


monthly_budget=float(input("how much can you pay per month?"))
months=0
while len(debts)>0:
    current_money=monthly_budget
    while current_money>0 and len(debts)>0:
            if current_money>= debts[0]["amount"]:
                current_money=current_money-debts[0]["amount"]
                debts.pop(0)
            else: 
                debts[0]["amount"]=debts[0]["amount"]-current_money
                current_money=0
    months=months +1  
print(f"you will finish your debts in ( {months} )months")





