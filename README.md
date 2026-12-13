# File Organization Workflow in Python


## About This Project

Sorting files into different project folders one by one takes time and can cause mistakes. I made this simple Python program to organize file details automatically. It checks if any file information is missing or repeated, puts the file into the right folder based on its type and project name, asks the user before moving anything, and saves all steps in a log file.

### Files in This Folder

-  **workflow.py** - The main Python code that checks and sorts the files.
-  **log.txt** - The text file where all output messages get saved automatically.

## How My Code Works (Step by Step)


### 1. Test Data (files list)

Instead of touching real files on my computer, I made a list of 5 fake files at the top of workflow.py. I added 4 test cases to check if the code handles problems properly:
-  **Normal files**: assignment1.pdf and Timetable.png with proper project names (College_Docs and Tech_Fest).
-  **Missing project**: BCA Sem1.docx where the project name is empty ("") to see if the code catches bad data.
-  **Duplicate file**: File ID 1 (assignment1.pdf) added twice to make sure the same file is not processed again.
-  **Upload error: intro.mp4 marked with "err"**: True to test if the program retries when an upload fails.

### 2. Checking Duplicates and Empty Fields

Inside the for loop, the program checks two things first:
-  **Duplicate check**: I used a list called used =. Whenever a file ID is checked, it gets added to used. If that ID shows up again, if fid in used: skips it using continue.
-  **Empty check**: Using if fname == "" or proj == "":, the program rejects files that are missing a name or project so the code does not crash.

### 3. Sorting by File Type (gettype function)

The gettype(name) function changes the file name to lowercase first (.lower()) so capital letters like .PNG still work. Then it uses if-elif-else to check the ending of the file and sorts it into Images, Documents, Videos, or Other. After that, it creates the folder path like /<Project>/<Type>/<Filename>.

### 4. Asking User Permission

Before doing any upload, the program stops and asks yes/no using input(). If the user types yes (or Yes/YES), it moves forward to upload; if the user says no, it cancels the action.

### 5. Retries and Hiding Keys (uploadfile function)

-  **Retry loop**: To stop infinite loops during an error, I used a while count <= 3: loop. For intro.mp4, the first 2 tries fail, wait 1 second using time.sleep(1), and pass on the 3rd try. If it fails 3 times, the loop stops and prints an error.
-  **Hiding secret keys**: I stored a fake apikey in the code, but printed safekey (*****) in the output so the real key never shows up in log.txt.

### 6. Saving the Log (writelog function)

Every message shown on the screen is also written into log.txt using open("log.txt", "a") and f.close().

## How to Run

1. Open workflow.py in Python IDLE.
2. Press F5 to run the file.
3. Type yes or no when it asks permission to move each file.
4. Open log.txt in the same folder to view the saved record.
