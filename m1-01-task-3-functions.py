#first task
def intinstr(a):
    k=0
    for i in a:
        if i.isdigit():
            k+=1
            print(i)
    if k>= 0:
        return None
    
print(intinstr("ab13"))         



def cleaned_word(c):
    for elements in c:
        if elements is None:
            print("False variable")
        else:
            print(elements.strip().lower())

list_test=["   abCDaaDe  ","  123$ ", "      "]    
print(cleaned_word(list_test))
    

