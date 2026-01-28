# path class which allows access to file system paths
from pathlib import Path
# current working directory
current_directory = Path.cwd()
# uses the file variable to access the name of this file aka script.py
current_file = Path(__file__).name

print(f"Files in {current_directory}:")

# prints the files in the cwd alone with it's content
for filepath in current_directory.iterdir():
    #ensures we don't enter an infinite loop by skipping itself (file)
    if filepath.name == current_file:
        continue
    
    #prints the files in the same directory as the script.py file
    print(f"    -{filepath.name}")
    if filepath.is_file():
        #sets the variable content to the content of the file 
        content = filepath.read_text(encoding='utf-8')
        #prints the content of the file 
        print(f"    content: {content}")
        # continues to the next file if one exists in the same directory
        
