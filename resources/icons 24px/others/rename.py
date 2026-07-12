import os
 
os.chdir('gray (24x24)')
print(os.getcwd())
 
for count, f in enumerate(os.listdir()):
    f_name, f_ext = os.path.splitext(f)
    new_name = f'gray {f_name}{f_ext}'
    print(new_name)
    os.rename(f, new_name)
