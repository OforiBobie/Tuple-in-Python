# a function to check whether a tuple is a palindrome or not
def palind(r):
    #find the lenght of thr tuple
    t=len(r)-1 #excluding the last index
    s=0# a variable to store the position of every item in the tuple
    while(s<t):#as long as there are characters in the tuple
        if(r[s]!=r[t]):#the first element and the last are not the same
            return False
        s+=1#next value in the tuple
        t-=1#the length of thr tuple is going to decrease
        return True
#create a tuple
r=(1,2,3,3,2,1)
if (palind(r)):
    print("The tuple is a palindrome")
else:
    print("The tuple is not a palindrome")