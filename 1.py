def a(n,x):
    if n>=1:
        x.append(input("Введите имя: "))
        return a(n-1,x)
    else:
        return x
def clean_names(text):
    if len(text)>=1:
        if type(text) == list:
            text = " ".join(text)
        text = text.split()
        text = ", ".join(text)
        text = text.title()
        text = text.strip()
        return text
    else:
        return ""
def main():
    t = int(input("Введите количество имен, что вы хотите ввести: "))
    r = []
    w = a(t,r)
    w = clean_names(w)
    print(w,clean_names("  аННА    иВАН   МАРИЯ  "),clean_names(" пЕТР "),clean_names("     "))
if __name__=="__main__":
    main()