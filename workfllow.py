import time
myToken = "secret191108"
safekey = "*****"

files = [
    {"id": 1, "name": "assignment1.pdf", "project": "College_Docs", "error": False},
    {"id": 2, "name": "Timetable.png", "project": "Tech_Fest", "error": False},
    {"id": 3, "name": "BCA Sem1.docx", "project": "", "error": False},          
    {"id": 1, "name": "assignment1.pdf", "project": "College_Docs", "error": False}, 
    {"id": 4, "name": "intro.mp4", "project": "Tech_Fest", "error": True}     
]

def writelog(text):
    print(text)
    f = open("log.txt", "a")
    f.write(text + "\n")
    f.close()

def gettype(name):
    n = name.lower()
    if n.endswith(".png") or n.endswith(".jpg"):
        return "Images"
    elif n.endswith(".pdf") or n.endswith(".docx") or n.endswith(".txt"):
        return "Documents"
    elif n.endswith(".mp4"):
        return "Videos"
    else:
        return "Other"
 
def uploadfile(item , folder):
    count = 1
    while count <= 3:
        writelog("Try " + str(count) + " (Key: " + safekey + ") sending " + item["name"])
        
        if item ["error"] == True and count < 3:
            writelog("Failed to upload, retrying...")
            time.sleep(1)
               
        else:
            writelog("Done! Saved in " + folder)
            return True
        count = count + 1
            
    writelog("Error: Upload failed 3 times.")
    return False

writelog("Starting workflow...")
used = []

for x in files:
    fid = x["id"]
    fname = x["name"]
    proj = x["project"]
    
    writelog("\nFile ID " + str(fid) + ": " + fname)
    
    
    if fid in used:
        writelog("Skipped: Duplicate ID")
        continue
        
    
    if fname == "" or proj == "":
        writelog("Rejected: Missing name or project")
        used.append(fid)
        continue
        

    ftype = gettype(fname)
    path = "/" + proj + "/" + ftype + "/" + fname
    writelog("Category : " +  ftype + " | Project : " + proj)
    
    
    choice = input("Allow moving " + fname + " to " + path + "? (yes/no): ")
    if choice == "yes" or choice == "YES" or choice == "Yes":
        uploadfile(x, path)
    else:
        writelog("User said no , cancelled")
        
    used.append(fid)

writelog("\nAll files checked.")
