"""Currency Converter - static rates with optional fees. Rates are illustrative."""
# Units of currency per 1 INR (illustrative static snapshot)
PER_INR={"INR":1.0,"USD":0.0119,"EUR":0.0110,"GBP":0.0094,"JPY":1.85,
         "AED":0.0437,"SGD":0.0160,"AUD":0.0183,"CAD":0.0164,"CHF":0.0105}
NAMES={"INR":"Indian Rupee","USD":"US Dollar","EUR":"Euro","GBP":"Pound Sterling",
       "JPY":"Japanese Yen","AED":"UAE Dirham","SGD":"Singapore Dollar",
       "AUD":"Australian Dollar","CAD":"Canadian Dollar","CHF":"Swiss Franc"}

def convert(amount, src, dst, fee_pct=0.0):
    if src not in PER_INR or dst not in PER_INR: raise ValueError("unsupported currency")
    inr=amount/PER_INR[src]; gross=inr*PER_INR[dst]
    fee=gross*fee_pct/100
    return {"gross":round(gross,2),"fee":round(fee,2),"net":round(gross-fee,2),
            "rate":round(PER_INR[dst]/PER_INR[src],6)}

def table(base="INR", amount=1000):
    return {c: convert(amount,base,c)["net"] for c in PER_INR if c!=base}

def main():
    print("Currency Converter Demo (static illustrative rates)")
    for amt,src,dst in [(10000,"INR","USD"),(500,"USD","INR"),(200,"EUR","GBP"),(1000,"INR","JPY")]:
        r=convert(amt,src,dst,fee_pct=1.0)
        print(f"  {amt:>8} {src} -> {dst}: {r['net']} (rate {r['rate']}, 1% fee {r['fee']})")
    print("\n1000 INR equals:")
    for cur,val in table().items(): print(f"  {cur} {val:>10}  {NAMES[cur]}")

if __name__=="__main__": main()
