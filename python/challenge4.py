firstName = input("What is your first name? ")
lastName = input("What is your last name? ")

def myFunction(whateveramelia):
      firstletter = (firstName[0])
      lastletters = lastName[-3:]
      username = firstletter + lastletters
      print(username)
      return username

username = myFunction(firstName)
