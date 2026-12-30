def calculate_bill(tot_bill,tip_perc,tot_ppl):
    amt = tot_bill + tot_bill*(tip_perc/100)
    return amt,amt/tot_ppl


tot_bill = float(input("enter total bill amt: "))
tip_perc = float(input("enter tip percentage: "))
tot_ppl = int(input("enter total number of ppl: "))

total_with_tip , each_person_pays = calculate_bill(tot_bill,tip_perc,tot_ppl)
print(f"total with tip {total_with_tip:.2f}")
print(f"each person pays {each_person_pays:.2f}")