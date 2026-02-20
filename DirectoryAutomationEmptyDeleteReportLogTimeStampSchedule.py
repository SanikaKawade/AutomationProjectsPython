import sys
import os
import time
import schedule

def DirectoryScanner(DirName = "Marvellous") :
    Border = "-"*53
    timestamp = time.ctime()

    Logfilename = "Marvellous%s.log" %(timestamp)
    Logfilename = Logfilename.replace(" ","_")
    Logfilename = Logfilename.replace(":","_")

    fobj = open(Logfilename,"w")

    fobj.write(Border+"\n")
    fobj.write("This is Log File created by Marvellous Automation\n")
    fobj.write("This is a Directory Cleaner Script\n")
    fobj.write(Border+"\n")

    Ret = False

    Ret = os.path.exists(DirName)

    if (Ret == False) :
        print("There is no such Directory...")
        return
    
    Ret = os.path.isdir(DirName)

    if (Ret == False) :
        print(" It is not a Directory...")
        return 
    
    FileCount = 0
    EmptyFileCount = 0
    
    for FloderName, SubFloder , FileName in os.walk(DirName) :

        for fname in FileName :
            FileCount = FileCount + 1

            fname = os.path.join(FloderName,fname)
            

            if (os.path.getsize(fname) == 0) : # Empty file
                EmptyFileCount = EmptyFileCount + 1
                os.remove(fname)

    fobj.write(Border+"\n")
    fobj.write("Total files scanned :"+str(FileCount)+"\n")
    fobj.write("Total Empty Files found :"+str(EmptyFileCount)+"\n")
    fobj.write("This Log file is created at :"+timestamp+"\n")
    fobj.write(Border+"\n")
  
    print(Border)     
    print("---------------- Automation Report -----------------")
    print("Total files scanned :",FileCount)
    print("Total Empty Files found :",EmptyFileCount)
    print(Border)   
       
    fobj.close()

def main():
    Border = "-"*53
    print(Border)
    print("--------- Marvellous Directory Automation -----------")
    print(Border)

    if (len(sys.argv) != 2) :
        print("Invalid Number of arguments")
        print("Please specify the Directory Name :")
        return
    
    #DirectoryScanner(sys.argv[1])
    schedule.every(1).minute.do(DirectoryScanner)

    while True :
        schedule.run_pending()
        time.sleep(1)

    print(Border)
    print("--------- Marvellous Directory Automation -----------")
    print(Border)



if __name__ == "__main__":
    main()