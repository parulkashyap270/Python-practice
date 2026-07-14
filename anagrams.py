def check_anagrams(string1, string2):
  string1 = string1.replace("."," ").lower()
  string2 = string1.replace("."," ").lower()

  if sorted(string1) == sorted(string2):
    return True
  else:
    return False

string1 = input("Enter the first string: ",)
string2 = input("Enter the second dtring: ",)
print("The strings are anagrams: ", check_anagrams(string1, string2))
