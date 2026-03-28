# 1. Print all vowels in 'HELLO'
s='HELLO'
v='aeiouAEIOU'
for i in s:
    if i in v:
        print(i)


# 2. Print "vowel" if character is vowel otherwise print character
s='HELLO'
for i in s:
    if i.lower() in 'aeiou':
        print('vowel')
    else:
        print(i)


# 3. Print all vowels in 'AKASH'
s='LOKESH'
for i in s:
    if i.lower() in 'aeiou':
        print(i)


# 4. Print all digits from string
s='HELLO 2005 $ @'
for i in s:
    if i.isdigit():
        print(i)


# 5. Print non-alphabet characters
s='HELLO 2005 $ @'
for i in s:
    if i.isalpha()==False:
        print(i)


# 6. Print non-alphanumeric characters
s='HELLO 2005 $ @'
for i in s:
    if i.isalnum()!=True:
        print(i)


# 7. Print each word with its length
s='HI HELLO PYTHON'
for i in s.split():
    print(i,len(i))


# 8. Print main diagonal star pattern
n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if row==col:
            print('*',end='')
        else:
            print(' ',end='')
    print()


# 9. Print secondary diagonal star pattern
n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if row+col==n+1:
            print('*',end=' ')
        else:
            print('@',end=' ')
    print()


# 10. Print main diagonal with @
n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if row==col:
            print('*',end=' ')
        else:
            print('@',end=' ')
    print()


# 11. Print checkerboard pattern
n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if row%2!=0:
            if col%2!=0:
                print('*',end=' ')
            else:
                print('@',end=' ')
        else:
            if col%2!=0:
                print('@',end=' ')
            else:
                print('*',end=' ')
    print()


# 12. Print full star square
n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        print('*',end=' ')
    print()


# 13. Print even columns as '*'
n=int(input())
for row in range(1,n+1):
    for col in range(1,n+1):
        if col%2!=1:
            print('*',end=' ')
        else:
            print('@',end=' ')
    print()


# 14. Print numbers 1 to 10
for i in range(1,11):
    print(i)


# 15. Print even numbers 1 to 10
for i in range(1,11):
    if i%2==0:
        print(i)


# 16. Sum of even numbers 1 to 10
sum=0
for i in range(2,11,2):
    sum+=i
print(sum)


# 17. Sum of odd numbers 1 to 10
summ=0
for i in range(1,11,2):
    summ+=i
print(summ)


# 18. Sum of numbers 1 to 10
summ=0
for i in range(1,11):
    summ+=i
print(summ)


# 19. Count even numbers between two numbers
a=int(input())
b=int(input())
c=0
for i in range(a,b+1):
    if i%2==0:
        c+=1
print(c)


# 20. Count odd numbers between two numbers
a=int(input())
b=int(input())
c=0
for i in range(a,b+1):
    if i%2!=0:
        c+=1
print(c)


# 21. Print 10 to 1
for i in range(10,0,-1):
    print(i)


# 22. Print -1 to -10
for i in range(-1,-11,-1):
    print(i)


# 23. Print -10 to -1
for i in range(-10,0):
    print(i)


# 24. Print odd index characters
s='LOKESH'
k=' '
for i in range(1,len(s),2):
    k+=s[i]
print(k)


# 25. Print even index with even digit
s='767780436'
for i in range(0,len(s),2):
    if int(s[i])%2==0:
        print(s[i])


# 26. Sum of even digits at even index
s='9626159576'
summ=0
for i in range(0,len(s),2):
    if int(s[i])%2==0:
        summ+=int(s[i])
print(summ)


# 27. Count given character
s='HI HELLO PYTHON'
ss=input()
c=0
for i in s:
    if i==ss:
        c+=1
print(c)


# 28. Reverse each word
s='HI HELLO PYTHON'
l=[]
for i in s.split():
    l.append(i[::-1])
print(' '.join(l))


# 29. Check anagram
s='RAT'
S1='ART'
if sorted(s)==sorted(S1):
    print('anagram')
else:
    print('not')


# 30. Count characters in string
s='Hello'
c=0
for i in s:
    c+=1
print(c)


# 31. Count alphabets, digits, special characters
s='Hi 2005 @'
acount=0
scount=0
dcount=0
lcount=0
for i in s:
    lcount+=1
    if i.isalpha():
        acount += 1
    elif i.isdigit():
        dcount += 1
    else:
        scount += 1
print('alphabets',acount)
print('special character',scount)
print('digits',dcount)
print('character',lcount)


# 32. Factorial of number
s=int(input())
fact=1
for i in range(1,s+1):
    fact=fact*i
print(fact)


# 33. Print characters in pairs
s='PYTHON'
for i in range(0,len(s),2):
    print(s[i],s[i+1])


# 34. Print vowels with index
s=input()
v='aeiouAEIOU'
for i in range(len(s)):
    if s[i] in v:
        print(s[i],i)


# 35. Sum integers including numeric strings
s=[10,20,30,'40']
ss=0
for i in s:
    if type(i)==int:
        ss+=i
    elif type(i)==str and i.isdigit():
        ss+=int(i)
print(ss)