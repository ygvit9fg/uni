# our goal is to write a prgoram to calculate the monthly annuity payment on a bank loan
# input - the amount of the loan in conventional units, the interest rate in percent, the term of the loan in months
# output - the monly annuity loan payment in conventional units
# formula for the monthly annuity loan payment: P = S * k: P - the monthly annuity loan payment in conventional units ;
# S - the amount of the loan in conventional units ; k - the annuity coeff
# formula for the annuity coeff: k = (MIR*(1+MIR)^LT)/((1+MIR)^LT - 1); LT - the term of the loan in months ; MIR - the monthly interest rate in shares
# MIR = LIR/12*100 ; LIR - the interest rate in percent
# loan - кредит ; annuity - аннуитент, короче это просто серия одинаковых енежных выплат которые либо ступают либо списываются с определенным промежутком времени
def annuity_coef(mir, lir, LT):
    result = mir * (1 + mir)**LT/((1+mir)**LT - 1)
    return result

def payment_calc(s, mir, lir, LT):
    # P = S * k
    k = annuity_coef(mir, lir, LT)
    return s * k

lir = float(input("interest rate in percent: "))
mir = lir/1200
LT = float(input("the term of loan in months: "))
s = float(input("the amount of the loan in conventional units: "))

final = payment_calc(s, mir, lir, LT)
print("monthly annuity payment on a bank loan:", final)
