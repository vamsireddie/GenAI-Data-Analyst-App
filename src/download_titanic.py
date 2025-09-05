import kagglehub
import shutil
import os

# Download dataset
path = kagglehub.dataset_download("yasserh/titanic-dataset")

# Find the CSV file (usually train.csv)
src = os.path.join(path, "train.csv")
dst = "/Users/vamsireddy/Downloads/projectsgenai/data/sample.csv"

shutil.copyfile(src, dst)
print(f"Copied Titanic dataset to {dst}")