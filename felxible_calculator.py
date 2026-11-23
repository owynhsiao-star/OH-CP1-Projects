#OH, period 1, Fexible calculator
endloop=False
while endloop==False:
    nums=[1,2,3,4,5,6,7]
    ch=str(input("Would you like to add all numbers, find the average, find the maximum of all the numbers, the minimum n of all the numbers, or multiply them")).strip().title()
    def calc(**r):
        lowest=0
        highest=0
        summ=0
        totalm=1
        if r["choice"]=="Minimum":
                for i in nums:
                    for num in nums:
                        if i<num:
                            lowest=i
                        else:
                            break
                    endloop=True
                    break
                print(lowest)
        elif r["choice"]=="Maximum":
            for i in nums:
                for num in nums:
                    if i>num:
                        highest=i
                endloop=True
                break
            print(highest)
        elif r["choice"]=="Add":
            for i in nums:
                for num in nums:
                    summ=i+num
                print(summ) 
                endloop=True
                break
        elif r["choice"]=="Average":
            for i in nums:
                for num in nums:
                    summ=i+num
                average=summ/(len(nums))
                print(round(average, 2))
                endloop=True
                break
        elif r["choice"]=="Multiply":
            for i in nums:
                totalm*=i
            print(totalm)
            endloop=True
        else:
            print("Not an option")
    while True:
        print(nums)
        c=(input("Would you like to add more numbers to the list? ")).strip().title()
        if c == "No":
            print(calc(choice=ch))
            ch2=input("Wanna do it again?").strip().title()
            if ch2=="Yes":
                endloop=False
            if ch2=="No":
                endloop=True     
