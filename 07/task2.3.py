import os 
from os.path import isdir, isfile

def tree(tree_save:dict = {}, path = "."):
    dir_list = os.listdir(path=path)
    print(f"{path}: {dir_list}")

    for file in dir_list:
        if isdir(f"{path}/{file}"):
            tree_save[f"{path}"] = [tree(tree_save=tree_save, path=f"{path}/{file}")]

        elif isfile(f"{path}/{file}"): 
            if tree_save.get(path):
                tree_save[path].append(file)
            else:
                tree_save[path] = [file]

    return tree_save

tree()