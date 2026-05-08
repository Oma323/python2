#Write a recursive function to 
#calcualte the sum of first n natural numbers

# def sum(n):
#     if(n==0):
#         return 0
#     else:
#         return(n+sum(n-1))


# print(sum(7))
#write recursive function to print all elements in the list
#Hint: Use index of list as parameters
fruits=["Apple","Grapes","banana","Stawberry"]

def elements(my_list, index=0):
    if(index==len(my_list)):
        return
    else:
        print(my_list[index])
        elements(my_list,index+1)
    
elements(fruits)    
    