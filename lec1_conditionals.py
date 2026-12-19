def main():
    leap_year= int(input("sir, what is the year now? "))
    if real_leap_year(leap_year) :
        print ("this is a leap year sir")
    else :
     print ("this is a normal year sir")

def real_leap_year(r):
   if r % 4 == 0 and r % 100 != 0 :
      return True
   elif r % 400 == 0  :
      return True 
   else :
       return False

main()