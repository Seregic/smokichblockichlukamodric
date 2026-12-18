def parse_item(line):
    line = line.split()
    line = "".join(line)
    line = line.split("|")
    if len(line)==3:
        y = line[2]
        i = 0
        while(i<len(y)):
            if y[i].isdigit():
                i+=1
            else:
                return None
        h = int(line[2])
        if h>0:
            r = line[0].split("-")
            if len(r)==2:
                r = "-".join(r)
                r = r.upper()
                line[0]=r
                return line
            else:
                return None
        else:
            return None
    else:
        return None
def main():
    print(parse_item(" bk-12 | Тетрадь | 4 "),parse_item(" pen-1|Ручка|0"),parse_item("a-3|Ластик|два"),parse_item("x-2|Папка" ))
if __name__=="__main__":
    main()