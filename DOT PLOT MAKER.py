import matplotlib.pyplot as plt
seq1=input("Enter the first sequence:").upper()
seq2=input("Enter the second sequence:").upper()
if not all(base in "ATGC_ " for base in seq1+seq2):
    print("Invalid input! Use only A, T, G, C, _ or spaces.")
    exit()
x=[]
y=[]
matches=0
for i in range(min(len(seq1),len(seq2))):
    if seq1[i]==seq2[i]:
        x.append(i)
        y.append(i)
        matches+=1
    
a= min(len(seq1),len(seq2))

similarity = str(matches)+"/"+str(a)
simi=matches/a
percsim=simi*100
print("Number of matching bases:", matches)
print("Similarity:", similarity)
print("Percentage Similarity:",percsim)

plt.scatter(x, y, s=50)

plt.xticks(range(len(seq1)), seq1)
plt.yticks(range(len(seq2)), seq2)

# Grid boundaries
plt.xticks([i - 0.5 for i in range(len(seq1) + 1)], minor=True)
plt.yticks([i - 0.5 for i in range(len(seq2) + 1)], minor=True)

plt.grid(which="minor")

plt.xlabel("Sequence 1")
plt.ylabel("Sequence 2")
plt.title("Dot Plot")

plt.show()

            
