# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit 5 | Q5.2
import pandas as pd
import matplotlib.pyplot as plt
data={
 "Name":[f"Student{i}" for i in range(1,21)],
 "Math":[78,85,90,67,55,92,73,88,61,95,80,76,84,69,91,58,87,72,82,64],
 "Python":[82,89,94,70,60,96,75,91,65,98,85,79,88,72,93,62,90,77,86,68],
 "English":[75,80,88,65,58,90,70,85,62,92,78,74,83,68,89,55,86,71,81,60],
 "Science":[80,87,92,68,57,94,72,89,63,96,82,77,86,70,91,59,88,74,84,66],
 "Computer":[88,92,96,75,62,98,80,94,68,99,89,83,91,76,95,64,93,81,90,71]
}
df=pd.DataFrame(data)
subjects=["Math","Python","English","Science","Computer"]
df["Total"]=df[subjects].sum(axis=1)
df["Percentage"]=df["Total"]/(len(subjects)*100)*100
df["Grade"]=pd.cut(df["Percentage"],[-1,39,49,59,69,100],labels=["F","D","C","B","A"])
print(df)
print("\\nSubject averages:\\n",df[subjects].mean())
# 1. Bar chart
avg=df[subjects].mean()
ax=avg.plot(kind="bar",figsize=(8,5),legend=True,title="Average Marks by Subject")
ax.set_ylabel("Average marks"); ax.grid(axis="y")
for i,v in enumerate(avg): ax.text(i,v+1,f"{v:.1f}",ha="center")
plt.tight_layout(); plt.savefig("subject_averages.png",dpi=300); plt.close()
# 2. Pie chart
counts=df["Grade"].value_counts().sort_index()
explode=[0.1 if x==counts.max() else 0 for x in counts]
plt.figure(figsize=(6,6)); plt.pie(counts,labels=counts.index,autopct="%1.1f%%",explode=explode)
plt.title("Grade Distribution"); plt.legend(counts.index); plt.savefig("grade_distribution.png",dpi=300); plt.close()
# 3. Histogram
plt.figure(figsize=(8,5)); plt.hist(df["Percentage"],bins=8,edgecolor="black")
plt.title("Student Percentage Distribution"); plt.xlabel("Percentage"); plt.ylabel("Students")
plt.grid(axis="y"); plt.legend(["Students"]); plt.savefig("percentage_histogram.png",dpi=300); plt.close()
print("Saved three charts as PNG files.")
