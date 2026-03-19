import hashlib

def cal_hash(file):
    sha256=hashlib.sha256()

    try:
        with open(file,"rb") as files :
            while chunk := files.read(4096):
                sha256.update(chunk)
            return sha256.hexdigest()
    except FileNotFoundError:
        print("File not found")
        return None
    

def main():
    file= input("Enter File Path: ")
    print("\n Generating initial hash")
    ori_hash= cal_hash(file)

    if ori_hash is None:
        return
    
    print("Original Hash: ", ori_hash)
    input("\nModify the file and press Enter to continue...")

    print("\nGenerating new hash...")
    new_hash = cal_hash(file)

    if new_hash is None:
        return

    print("New Hash:", new_hash)

    if ori_hash == new_hash:
        print("\n File Integrity Maintained")
    else:
        print("\n File Modified! Integrity Compromised")

if __name__ == "__main__":
    main()