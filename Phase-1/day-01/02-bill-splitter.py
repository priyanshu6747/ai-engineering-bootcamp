tot_bill = float(input("enter total bill amt: "))
tip_perc = float(input("enter tip percentage: "))
tot_ppl = int(input("enter total number of ppl: "))

amt = tot_bill + tot_bill*(tip_perc/100)
print(f"total with tip {amt:.2f}")
print(f"each person pays {amt/tot_ppl:.2f}")
