def make_rating(students):
    if len(students)>=1:
        students = sorted(students,key=lambda x: x[0].lower())
        students = sorted(students,key=lambda x: -x[1])
        return students
    else:
        return []
def main():
    print(make_rating([("Борис", 80), ("анна", 95), ("Вера", 80), ("Глеб", 95)]),make_rating([]))
if __name__=="__main__":
    main()