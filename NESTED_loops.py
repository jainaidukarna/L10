word=str(input("enter a word of your choice"))
letter=str(input("enter a letter of your choice"))
i=0
count=0
while(i<len(word)):

    if(word[i]==letter):
        count=count+1
    i=i+1
print("the letter",letter,"came",count,"time/s")