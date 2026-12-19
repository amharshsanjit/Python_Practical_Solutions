# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit 4 | Q4.1
from collections import Counter
from datetime import datetime
levels=["INFO","WARNING","ERROR"]
messages=[
 "Server started successfully","User login completed","Database connection established",
 "Request processed successfully","Cache updated","File uploaded successfully",
 "Warning disk space is low","User session expired","Request processed with warning",
 "Error database connection failed","Backup completed successfully","New user registered",
 "Warning high memory usage","Request processed successfully","Error file not found",
 "Server health check passed","User login completed","Warning slow response detected",
 "Error payment service unavailable","Server shutdown requested","Database backup completed",
 "Request processed successfully"
]
with open("server.log","w") as f:
    for i,msg in enumerate(messages):
        level=levels[i%3]
        f.write(f"2026-12-{(i%28)+1:02d} 10:{i%60:02d}:00 {level} {msg}\\n")
with open("server.log") as f: lines=f.readlines()
words=Counter(w.strip(".,:").lower() for line in lines for w in line.split())
counts={level:sum(level in line for line in lines) for level in levels}
report=(f"LOG REPORT\\nLines: {len(lines)}\\nWords: {sum(len(x.split()) for x in lines)}"
        f"\\nCharacters: {sum(map(len,lines))}\\nSeverity: {counts}\\nTop words: {words.most_common(5)}\\n")
with open("report.txt","w") as f: f.write(report)
with open("audit.txt","a") as f: f.write("Executed: "+datetime.now().isoformat()+"\\n")
print(report)
