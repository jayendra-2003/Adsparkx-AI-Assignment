import os

def file_serch(query):
  files=os.listdir("data")
  query=query.lower()
  best_score=0
  best_file = ""
  for f in files:
    score=0
    with open("data/"+f,"r") as file:
      content=file.read().lower()
    
    for word in query.split():
      if word in content:
        score+=1;
    if score > best_score:
        best_score = score
        best_file = f
    #print(f,"->", score)
        print(f)
        print("Best File:", best_file)
        print("Best Score:", best_score)

query= input()
print(file_serch(query))


