dictionary = {
    "jpg" : "image/jpeg",
    "jpeg": "image/jpeg",
    "png" : "image/png",
    "gif" : "image/gif",
    "txt" : "text/plain",  
    "pdf" : "application/pdf",
    "zip" : "application/zip"
}

def extension():
    text = input("File name: ").strip().lower().split('.')
    if text[-1] in dictionary:#text[-1]是字符串，text[-1:]是列表
        print(dictionary[text[-1]])
    else:
        print("application/octet-stream")


def main():
    extension()
    
main()
