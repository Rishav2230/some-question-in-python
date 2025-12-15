ch=(input("Enter the single alphabet:"))
if len(ch)==1:
   if('a'<=ch<='z') or ('A' <= ch <='Z'):
      if ch in 'aeiouAEIOU':
         print("vowel")
      else:
         print("Consonent")
   else:
      print("Invalid Input.Please input alphabet only(No.not allow or symbol here)")  
else:
   print("invalid input. please enter only one character")      