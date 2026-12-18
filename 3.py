def select_orders(codes):
    if len(codes)>=1:
        codes = " ".join(codes)
        codes = codes.upper()
        codes = codes.split()
        codes = list(filter(lambda x: len(x.split("-"))==2 and x.split("-")[0]=="ORD" and len(x.split("-")[1])==4 and x.split("-")[1].isdigit(),codes))
        return codes
    else:
        return []
def main():
    print(select_orders([" ord-0123 ", "ORD-77", "abc-1234", "Ord-9981", "ORD-12A4"]),select_orders([]))
if __name__=="__main__":
    main()