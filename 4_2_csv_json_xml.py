# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit 4 | Q4.2
import csv,json,xml.etree.ElementTree as ET
rows=[
 ["ID","Name","Branch","Score","Status"],
 [1,"Asha","CSE",88,"Pass"],[2,"Ravi","ECE",72,"Pass"],[3,"Mina","CSE",95,"Pass"],
 [4,"John","ME",45,"Fail"],[5,"Sara","ECE",81,"Pass"],[6,"Ali","CSE",67,"Pass"],
 [7,"Neha","ME",90,"Pass"],[8,"Dev","ECE",55,"Fail"],[9,"Ira","CSE",78,"Pass"],
 [10,"Kabir","ME",84,"Pass"],[11,"Tia","ECE",92,"Pass"]
]
with open("students.csv","w",newline="") as f: csv.writer(f).writerows(rows)
with open("students.csv") as f: data=list(csv.DictReader(f))
for r in data: r["ID"]=int(r["ID"]); r["Score"]=float(r["Score"])
clean=[r for r in data if r["Score"]>=60]
scores=[r["Score"] for r in data]
groups={}
for r in data: groups.setdefault(r["Branch"],[]).append(r["Score"])
print("Count:",len(data),"Mean:",sum(scores)/len(scores),"Min:",min(scores),"Max:",max(scores))
for k,v in groups.items(): print(k,"count",len(v),"mean",sum(v)/len(v))
with open("students.json","w") as f: json.dump(clean,f,indent=4)
root=ET.Element("Students")
for r in clean:
    student=ET.SubElement(root,"Student")
    for k,v in r.items(): ET.SubElement(student,k).text=str(v)
ET.ElementTree(root).write("students.xml",encoding="unicode")
html="<html><head><style>table{border-collapse:collapse}td,th{border:1px solid;padding:8px}</style></head><body><h2>Student Report</h2><table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>"
for r in clean: html+="<tr>"+"".join(f"<td>{r[k]}</td>" for k in r)+"</tr>"
html+="</table></body></html>"
open("students.html","w").write(html)
print("Exported students.json, students.xml and students.html")
