# name= input("Enter your name :")
# email = input("Enter Your Email :")
# camera = int(input("Enter a megapixel of camera you want ? for ex :(50 ,80, 100, 120) :"))
# internalstorage = int(input("Enter in internal storage in gb you want ? for ex (64 , 128 , 256 , 312) :"))
# fp = input("Do you want finger print feature ? (Yes / No)")
# if camera == 50 and internalstorage == 64 and fp == "no" :
#  print("Dear {name} asper your requirements , you will have these phone under specific budget \n 1. Samsung A20 (Rs .20000),\n 2. Infinix Note 8  (Rs .22000) \n 3. Motrolla (Rs .25000) ")
# elif camera == 80 and internalstorage == 128 and fp == "yes" :
#  print("Dear {name} asper your requirements , you will have these phone under specific budget \n 1. Samsung S8 (Rs .26000),\n 2. Samsung Note 11  (Rs .30000) \n 3. Motrolla (Rs .25000) ")
# elif camera == 100 and internalstorage == 256 and fp == "yes" :
#  print("Dear {name} asper your requirements , you will have these phone underspecific budget \n 1. Vivo A20 (Rs .31000),\n 2. Infinix 50i (Rs .32000) \n 3. Motrolla 30A (Rs .35000) ")
# elif camera == 120 and internalstorage == 312 and fp == "yes" :
#  print("Dear {name} asper your requirements , you will have these phone underspecific budget \n 1.  Redmy (Rs .40000),\n 2. IPhone (Rs .50000) \n 3. samsung galaxy (Rs .52000) ")
# else :
#  print("Try Again")

print("\t\t\t\tEnter your Details:")
name= input("Enter your Name:\n")
email = input("Enter Your Email:\n")
budget= int(input("Enter your Budget\n1000000-3000000, 3000000-6000000, 6000000-10000000, 10000000 and above: "))
car_type= input("Enter Your car type Suv/Sedan:\n ")
cc= int(input("Enter your CC\n1000-2000, 2000-3000, 3000-4000, 4000-5000:\n "))
sitting_capacity= int(input("Enter your Sitting Capacity:(2,,4,6,8):\n"))
gear = input("Enter your Gear choices Auto\Manual:\n")
sunroof = input("Do you need more features like Sunroof yes/no:\n")

# suv / sedan (suv - jeep like or up-lifts cars ,sedan - civic , corolla , insight , hundai)")

if budget >= 1000000 and budget < 3000000 and sunroof == "yes" and sitting_capacity == 2 and cc >= 1000 and cc < 2000 and gear == "Manual" and car_type == "Suv":
 print("Dear {name} asper your requirements , you will have these Cars specific budget \n 1. Jeep 2000 model (Rs .12000000),\n 2. Lanclusor   (Rs .22000000).")
elif budget >= 3000000 and budget < 6000000 and sunroof == "no" and sitting_capacity == 4 and cc >= 2000 and cc < 3000 and gear == "Auto" and car_type == "Sedan":
 print("Dear {name} asper your requirements , you will have these Cars specific budget \n 1. Civic 2019 model (Rs .5000000),\n 2. Corolla   (Rs .5500000). ")

elif (budget >= 6000000 and budget < 10000000) and (sunroof == "yes") and (sitting_capacity == 6) and (cc >= 3000 and cc < 4000) and (gear == "Auto") and (car_type == "Suv"):
 print("Dear {name} asper your requirements , you will have these Cars specific budget \n 1. Lifts Car 2024 model (Rs .8000000),\n 2. Hundai   (Rs .9000000). ")

elif budget >= 10000000 and sunroof == "yes" and sitting_capacity == 8 and cc >=4000 and cc < 5000 and gear == "Uuto" and car_type == "Suv":
 print("Dear {name} asper your requirements , you will have these Cars specific budget \n 1. Hundai 2026 model (Rs .120000000),\n 2. Corolla   (Rs .10500000). ")
else:
    print("Insufficient Balance")