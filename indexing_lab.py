text = "PYTHON"


#Build an index map

#PYTHON-->0,1,2,3,4,5 THIS IS FROM BEGINING
#PYTHON-->-6,-5,-4,-3,-2,-1 THIS IS FROM END

print(text[0])
print(text[2])
print(text[-2])
print(text[-1])

#Extract text using slices

print(text[0:3])
print(text[3:6])
print(text[0:2])
print(text[2:7])
print(text[0:7:2])
#print(text[0:0:-1])
print(text[::-1])

#Debug indexing mistakes

text = "AI"
print(text[1])

"""
---------------------------------------------------------------------------
IndexError                                Traceback (most recent call last)
Cell In[1], line 2
      1 text = "AI"
----> 2 print(text[2])

IndexError: string index out of range


"""

print(text[0:2])

print(text[0:10])


#Extract a structured identifier

request_id = "AI-2026-0042"


prefix=request_id[0:2]

year=request_id[3:7]

serial=request_id[8:12]

print(f"Prefix: {prefix}")
print(f"Year: {year}")
print(f"Serial: {serial}")

#ML-2027-0199  

request_id = "ML-2027-0199"

prefix=request_id[0:2]

year=request_id[3:7]

serial=request_id[8:12]

print(f"Prefix: {prefix}")
print(f"Year: {year}")
print(f"Serial: {serial}")
